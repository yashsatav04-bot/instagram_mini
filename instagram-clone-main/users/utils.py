from django.core.exceptions import ValidationError
from pathlib import Path

try:
    import magic  # type: ignore
except Exception:
    magic = None


def is_valid_media_file(file):
    """ 
        This function is used to validate if the uploaded file is a valid media file.
        Accepted file type are:
        - Audio: .mpeg, .ogg, .opus & .wav
        - Images: .jpg, .jpeg & .png
        - Video: .3gpp, .mp4, .mpeg &.ogg
    """
    accept_mime = {
        'audio/mpeg',
        'audio/ogg',
        'audio/opus',
        'audio/wav',
        'image/jpg',
        'image/jpeg',
        'image/png',
        'video/mp4',
        'video/mpeg',
        'video/ogg',
        'video/3gpp; audio/3gpp',   # if it doesn't contain video.
    }
    accept_ext = {'.3gpp', '.jpg', '.jpeg', '.mp4', '.mpeg', '.ogg', '.opus', '.png', '.wav'}

    if magic is not None:
        file_mime_type = magic.from_buffer(file.read(2048), mime=True)
        file.seek(0)
    else:
        # Fallback for environments where libmagic is unavailable (e.g. Windows).
        file_mime_type = getattr(file, 'content_type', None)

    file_ext = Path(getattr(file, 'name', '')).suffix.lower()

    if file_mime_type not in accept_mime and file_ext not in accept_ext:
        raise ValidationError('Unsupported file format!')
