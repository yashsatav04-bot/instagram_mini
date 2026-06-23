from django.core.exceptions import ValidationError
from pathlib import Path

try:
    import magic  # type: ignore
except Exception:
    magic = None


def is_image_file(file):
    """ 
        This function is used to validate if the uploaded profile picture file is an image file.
        Accepted image file extensions/type are: .jpg, .jpeg & .png
    """
    accept_mime = {'image/jpg', 'image/jpeg', 'image/png'}
    accept_ext = {'.jpg', '.jpeg', '.png'}

    file_mime_type = None
    if magic is not None:
        file_mime_type = magic.from_buffer(file.read(2048), mime=True)
        file.seek(0)
    else:
        # Fallback for environments where libmagic is unavailable (e.g. Windows).
        file_mime_type = getattr(file, 'content_type', None)

    file_ext = Path(getattr(file, 'name', '')).suffix.lower()
    if file_mime_type not in accept_mime and file_ext not in accept_ext:
        raise ValidationError('Unsupported file type for profile picture!')
