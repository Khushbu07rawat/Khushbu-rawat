
import { useState } from "react";
import {
  UploadCloud,
  FileText,
  X,
  CheckCircle2,
  BookOpen,
  ArrowLeft
} from "lucide-react";
import { Link } from "react-router-dom";
import "./Upload.css";
import SideBar from "../components/SideBar";

function Upload() {
  const [files, setFiles] = useState([]);
  const [subject, setSubject] = useState("");
  const [category, setCategory] = useState("Notes");
  const [dragging, setDragging] = useState(false);

  const handleFiles = (selectedFiles) => {
    const pdfFiles = Array.from(selectedFiles).filter(
      (file) => file.type === "application/pdf"
    );

    setFiles((previous) => [...previous, ...pdfFiles]);
  };

  const removeFile = (index) => {
    setFiles((previous) => previous.filter((_, i) => i !== index));
  };

  const handleSubmit = (e) => {
    e.preventDefault();

    if (!subject.trim()) {
      alert("Please enter a subject name.");
      return;
    }

    if (files.length === 0) {
      alert("Please select at least one PDF.");
      return;
    }

    alert("Upload interface is ready! We will connect the backend next.");
  };

  return (

    <div className="upload-page">

       <aside className="">
              <SideBar />
              
        </aside>
      <main className="upload-main">
      <header className="upload-header">
        
        <h2>Study Materials</h2>
        <p>Upload your documents and build your personal study library.</p>
      </header>

      <form className="upload-container" onSubmit={handleSubmit}>
        <div className="upload-section-heading">
          <div className="upload-heading-icon">
            <BookOpen size={23} />
          </div>
          <div>
            <h3>Add Study Materials</h3>
            <p>Organize your documents by subject and material type.</p>
          </div>
        </div>

        <div className="upload-form-group">
          <label htmlFor="subject">Subject Name</label>
          <input
            id="subject"
            type="text"
            placeholder="e.g. Data Structures"
            value={subject}
            onChange={(e) => setSubject(e.target.value)}
          />
        </div>

        <div className="upload-form-group">
          <label htmlFor="category">Material Category</label>
          <select
            id="category"
            value={category}
            onChange={(e) => setCategory(e.target.value)}
          >
            <option value="Notes">Lecture Notes</option>
            <option value="PYQ">Previous Year Question Paper</option>
            <option value="Syllabus">Syllabus</option>
            <option value="Textbook">Textbook</option>
            <option value="Other">Other</option>
          </select>
        </div>

        <div className="upload-form-group">
          <label>Upload PDF Documents</label>

          <label
            className={`upload-dropzone ${dragging ? "dragging" : ""}`}
            onDragOver={(e) => {
              e.preventDefault();
              setDragging(true);
            }}
            onDragLeave={() => setDragging(false)}
            onDrop={(e) => {
              e.preventDefault();
              setDragging(false);
              handleFiles(e.dataTransfer.files);
            }}
          >
            <input
              type="file"
              accept=".pdf,application/pdf"
              multiple
              hidden
              onChange={(e) => {
                handleFiles(e.target.files);
                e.target.value = "";
              }}
            />

            <div className="upload-cloud-icon">
              <UploadCloud size={34} />
            </div>

            <h3>Drag and drop your files here</h3>
            <p>or <span>browse files</span> from your computer</p>
            <small>PDF files only</small>
          </label>
        </div>

        {files.length > 0 && (
          <div className="selected-files">
            <h4>Selected Documents ({files.length})</h4>

            {files.map((file, index) => (
              <div className="selected-file" key={`${file.name}-${index}`}>
                <div className="selected-file-icon">
                  <FileText size={21} />
                </div>

                <div className="selected-file-info">
                  <strong>{file.name}</strong>
                  <small>{(file.size / 1024 / 1024).toFixed(2)} MB</small>
                </div>

                <CheckCircle2 className="file-check" size={19} />

                <button
                  type="button"
                  className="remove-file"
                  onClick={() => removeFile(index)}
                  aria-label={`Remove ${file.name}`}
                >
                  <X size={18} />
                </button>
              </div>
            ))}
          </div>
        )}

        <div className="upload-note">
          <FileText size={18} />
          <p>
            Your documents will be organized by subject. Later, Prepzyra
            will process them to provide AI-powered answers.
          </p>
        </div>

        <button type="submit" className="upload-submit">
          <UploadCloud size={19} /> Continue
        </button>
      </form>
      </main>  
    </div>
  );
}

export default Upload;
