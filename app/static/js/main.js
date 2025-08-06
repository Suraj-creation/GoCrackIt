document.addEventListener('DOMContentLoaded', function () {
    const loadingStatus = document.getElementById('loading-status');
    let loadingModal;

    // --- Input Bar Elements ---
    const fileInput = document.getElementById('file-upload');
    const textInput = document.getElementById('text-input');
    const audioBtn = document.getElementById('record-audio-btn');
    const audioInput = document.getElementById('audio-upload');
    const extractBtn = document.getElementById('extract-btn');
    const inputBarForm = document.getElementById('input-bar-form');
    const inputFeedback = document.getElementById('input-feedback');
    const fileUploadBtn = document.getElementById('file-upload-btn');

    // --- File Upload ---
    if (fileInput && fileUploadBtn) {
        fileUploadBtn.addEventListener('click', () => fileInput.click());
        fileInput.addEventListener('change', () => {
            if (fileInput.files.length) {
                const fileName = fileInput.files[0].name;
                inputFeedback.innerHTML = `<span class="text-success">"${fileName}" file has been uploaded.</span>`;
                // Clear other inputs
                if (textInput) textInput.value = '';
                if (audioInput) audioInput.value = '';
            } else {
                inputFeedback.textContent = '';
            }
        });
    }

    // --- Text Input ---
    if (textInput) {
        textInput.addEventListener('input', () => {
            if (textInput.value.trim()) {
                inputFeedback.innerHTML = '<span class="text-info">Text has been entered.</span>';
                // Clear other inputs
                if (fileInput) fileInput.value = '';
                if (audioInput) audioInput.value = '';
            } else {
                inputFeedback.textContent = '';
            }
        });
    }

    // --- Audio Record/Upload ---
    let recording = false;
    let mediaRecorder, audioChunks = [];
    
    if (audioBtn && audioInput) {
        audioBtn.addEventListener('click', () => {
            if (!recording) {
                if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) {
                    navigator.mediaDevices.getUserMedia({ audio: true })
                        .then(stream => {
                            mediaRecorder = new MediaRecorder(stream);
                            audioChunks = [];
                            mediaRecorder.ondataavailable = e => audioChunks.push(e.data);
                            mediaRecorder.onstop = () => {
                                const audioBlob = new Blob(audioChunks, { type: 'audio/wav' });
                                const audioFile = new File([audioBlob], "recorded_audio.wav", { type: 'audio/wav' });
                                
                                // Create a new FileList-like object
                                const dataTransfer = new DataTransfer();
                                dataTransfer.items.add(audioFile);
                                audioInput.files = dataTransfer.files;
                                
                                inputFeedback.innerHTML = '<span class="text-success">Audio has been recorded.</span>';
                                
                                // Stop all tracks to release microphone
                                stream.getTracks().forEach(track => track.stop());
                            };
                            mediaRecorder.start();
                            recording = true;
                            audioBtn.classList.add('recording');
                            inputFeedback.innerHTML = '<span class="text-warning">🔴 Recording... Click again to stop</span>';
                            // Clear other inputs
                            if (textInput) textInput.value = '';
                            if (fileInput) fileInput.value = '';
                        })
                        .catch((error) => {
                            inputFeedback.innerHTML = '<span class="text-danger">❌ Microphone access denied</span>';
                        });
                } else {
                    inputFeedback.innerHTML = '<span class="text-danger">❌ Audio recording not supported</span>';
                }
            } else {
                if (mediaRecorder && recording) {
                    mediaRecorder.stop();
                    recording = false;
                    audioBtn.classList.remove('recording');
                }
            }
        });
        
        audioInput.addEventListener('change', () => {
            if (audioInput.files && audioInput.files.length) {
                const fileName = audioInput.files[0].name;
                inputFeedback.innerHTML = `<span class="text-success">"${fileName}" file has been uploaded.</span>`;
            }
        });
    }

    // --- Extract Data (Send) ---
    if (inputBarForm) {
        const loadingModalEl = document.getElementById('loadingModal');
        if (loadingModalEl) {
            loadingModal = new bootstrap.Modal(loadingModalEl);
        }

        inputBarForm.addEventListener('submit', function (e) {
            e.preventDefault();

            // Clear previous results and hide the review area
            const reviewArea = document.getElementById('review-area');
            if (reviewArea) {
                reviewArea.style.display = 'none';
            }
            const personalInfoContainer = document.getElementById('personal-info-plain');
            const workContainer = document.getElementById('work-experience-json');
            const eduContainer = document.getElementById('education-json');
            if (personalInfoContainer) personalInfoContainer.innerHTML = '';
            if (workContainer) workContainer.innerHTML = '';
            if (eduContainer) eduContainer.innerHTML = '';
            
            // Show processing message
            inputFeedback.innerHTML = '<span class="text-info">⏳ Processing...</span>';
            
            const formData = new FormData();
            
            // Add text input if provided
            if (textInput && textInput.value.trim()) {
                formData.append('text', textInput.value.trim());
            }
            
            // Add file if uploaded
            if (fileInput && fileInput.files.length > 0) {
                formData.append('file', fileInput.files[0]);
            }
            
            // Add audio if recorded or uploaded
            if (audioInput && audioInput.files.length > 0) {
                formData.append('audio', audioInput.files[0]);
            }
            
            // Check if any input was provided
            if (!textInput.value.trim() && (!fileInput || fileInput.files.length === 0) && (!audioInput || audioInput.files.length === 0)) {
                inputFeedback.innerHTML = '<span class="text-danger">❌ No input provided. Please provide text, upload a file, or record audio.</span>';
                return;
            }
            
            if (loadingStatus && loadingModal) {
                loadingStatus.textContent = 'Uploading and processing your document...';
                loadingModal.show();
            }
            
            fetch('/extract/', {
                method: 'POST',
                body: formData
            })
            .then(res => {
                if (loadingStatus) loadingStatus.textContent = 'Extracting information with AI...';
                return res.json();
            })
            .then(data => {
                if (loadingModal) loadingModal.hide();
                
                if (data.result) {
                    inputFeedback.innerHTML = '<span class="text-success">✅ Data extracted successfully!</span>';
                    displayExtractedData(data.result);
                } else {
                    inputFeedback.innerHTML = '<span class="text-danger">❌ Extraction failed: ' + (data.error || 'An unknown error occurred.') + '</span>';
                }
            })
            .catch(err => {
                if (loadingModal) loadingModal.hide();
                inputFeedback.innerHTML = '<span class="text-danger">❌ A critical error occurred. Please try again.</span>';
            })
            .finally(() => {
                // Reset all inputs after submission
                if (textInput) textInput.value = '';
                if (fileInput) fileInput.value = '';
                if (audioInput) audioInput.value = '';
            });
        });
    }

    // --- Display Extracted Data in Review Area ---
    function displayExtractedData(result) {
        const personalInfoContainer = document.getElementById('personal-info-plain');
        const workContainer = document.getElementById('work-experience-json');
        const eduContainer = document.getElementById('education-json');
        
        if (!personalInfoContainer || !workContainer || !eduContainer) {
            return;
        }

        // Show the review area
        const reviewArea = document.getElementById('review-area');
        if (reviewArea) {
            reviewArea.style.display = 'block';
            reviewArea.classList.add('show');
            reviewArea.style.display = 'block';
            reviewArea.classList.add('show');
        }

        // Clear previous content
        personalInfoContainer.innerHTML = '';
        workContainer.innerHTML = '';
        eduContainer.innerHTML = '';

        const { personal_information, experience, education } = result;

        // Populate Personal Info (plain text format)
        if (personal_information) {
            // Create a document fragment to build the content
            const fragment = document.createDocumentFragment();
            
            // Define the order and labels for personal information
            const personalInfoOrder = [
                { key: 'name', label: 'Name' },
                { key: 'phone_number', label: 'Phone number' },
                { key: 'email', label: 'Email' },
                { key: 'linkedin_url', label: 'LinkedIn URL' },
                { key: 'total_years_of_experience', label: 'Total years of experience' },
                { key: 'summary', label: 'About me / Bio / Summary' }
            ];
            
            // Create and append elements for each piece of personal information
            personalInfoOrder.forEach(item => {
                const value = personal_information[item.key] || 'Not specified';
                
                const p = document.createElement('p');
                p.innerHTML = `<strong>${item.label}:</strong> <span class="editable" data-key="${item.key}">${value}</span>`;
                fragment.appendChild(p);
            });
            
            // Append the fragment to the container
            personalInfoContainer.appendChild(fragment);
        }

        // Populate Work Experience (JSON format)
        if (experience && Array.isArray(experience) && experience.length > 0) {
            const experienceJson = JSON.stringify(experience, null, 2);
            workContainer.textContent = experienceJson;
        } else {
            workContainer.textContent = '[]';
        }

        // Populate Education (JSON format)
        if (education && Array.isArray(education) && education.length > 0) {
            const educationJson = JSON.stringify(education, null, 2);
            eduContainer.textContent = educationJson;
        } else {
            eduContainer.textContent = '[]';
        }

        // Enable inline editing for personal info
        enableInlineEditing(personalInfoContainer);
        
        // Scroll to review area
        setTimeout(() => {
            reviewArea.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }, 100);
    }

    // --- Enable Inline Editing ---
    function enableInlineEditing(container) {
        container.addEventListener('click', function (e) {
            const target = e.target;
            
            // Check if the clicked element is an editable field
            if (target.classList.contains('editable') && !target.isContentEditable) {
                
                // Make the field editable
                target.contentEditable = true;
                target.focus();
                
                // Add a class to indicate editing
                target.classList.add('editing');
                
                // Save original value
                const originalValue = target.textContent;
                
                // Handle blur event (when focus is lost)
                target.addEventListener('blur', () => {
                    target.contentEditable = false;
                    target.classList.remove('editing');
                    
                    // Here you can add logic to save the updated value
                    const updatedValue = target.textContent;
                    if (updatedValue !== originalValue) {
                        // For example, you could send the update to the server
                        console.log(`Value for ${target.dataset.key} updated to: ${updatedValue}`);
                    }
                }, { once: true }); // Use 'once' to remove the listener after it runs
                
                // Handle Enter key to save changes
                target.addEventListener('keydown', (event) => {
                    if (event.key === 'Enter') {
                        event.preventDefault(); // Prevent new line
                        target.blur(); // Trigger the blur event to save
                    } else if (event.key === 'Escape') {
                        target.textContent = originalValue; // Revert changes
                        target.blur();
                    }
                });
            }
        });
    }

    // --- Escape HTML Utility ---
    function escapeHtml(text) {
        if (!text) return '';
        return text
            .replace(/&/g, '&')
            .replace(/</g, '<')
            .replace(/>/g, '>')
            .replace(/"/g, '"')
            .replace(/'/g, '&#039;');
    }

    // --- Accessibility: Focus visible for keyboard navigation ---
    document.body.addEventListener('keyup', function (e) {
        if (e.key === 'Tab') {
            document.body.classList.add('user-is-tabbing');
        }
    });
    document.body.addEventListener('mousedown', function () {
        document.body.classList.remove('user-is-tabbing');
    });
});
