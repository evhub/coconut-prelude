#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4d7270fc

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Image.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Image (the diagrams-lib package): pictures made of pixels, from
files or functions. An image is as many units wide as it has pixels, so it's
often scaled:

    match unsafePerformIO(loadImageEmb("cat.png")):
        case Right(img):
            image(img) |> sized$(mkWidth(3))

What's embedded is part of the output, and what's external is only a link to a
file. Of an image file, only its size is read, so that it can be a PNG, a JPEG,
a GIF, or a WebP, and it's embedded as it is.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



import struct as _struct  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)
import zlib as _zlib  #17 (line in Coconut source)

from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.types import Either  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.Control.Exception import try_  #21 (line in Coconut source)
from prelude.Data.ByteString import readFile  #22 (line in Coconut source)
from prelude.Data.Colour import AlphaColour  #23 (line in Coconut source)
from prelude.Data.Colour import Colour  #23 (line in Coconut source)
from prelude.Data.Either import either  #24 (line in Coconut source)
from prelude.Data.Monoid import Any  #25 (line in Coconut source)
from prelude.Diagrams.Attributes import colorToSRGBA  #26 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import getEnvelope  #27 (line in Coconut source)
from prelude.Diagrams.Core.Query import Query  #28 (line in Coconut source)
from prelude.Diagrams.Core.Trace import getTrace  #29 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #30 (line in Coconut source)
from prelude.Diagrams.Core.Transform import identity  #30 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #31 (line in Coconut source)
from prelude.Diagrams.Core.Types import mkQD  #31 (line in Coconut source)
from prelude.Diagrams.TwoD.Shapes import rect  #32 (line in Coconut source)


class _coconut_union_ImageData(_coconut.union_base):  #35 (line in Coconut source)
    """
    data ImageData :: Type -> Type
    -- a file's contents, with their MIME type, or a path or URL
    """  #39 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    if TYPE_CHECKING:  #35 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ImageRaster], _coconut.typing.Type[ImageRef], _coconut.typing.Type[ImageNative]], ...]]'  #35 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ImageData]]'  #35 (line in Coconut source)
    else:  #35 (line in Coconut source)
        _coconut_union_variants = ('ImageRaster', 'ImageRef', 'ImageNative')  #35 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ImageData = _coconut.class_named(_coconut_py_str('ImageData'))(_coconut_union_ImageData)  #35 (line in Coconut source)
class ImageRaster(_coconut_union_ImageData, _coconut.NamedTuple("ImageRaster", [("contents", 'bytes'), ("mime", 'str')]), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('contents', 'mime')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        contents: bytes  #40 (line in Coconut source)
        mime: str  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contents, mime,) = _coconut.data_field_getters(2)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contents', 'mime'))  #40 (line in Coconut source)
class ImageRef(_coconut_union_ImageData, _coconut.NamedTuple("ImageRef", [("path", 'str')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('path',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        path: str  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #41 (line in Coconut source)
class ImageNative(_coconut_union_ImageData, _coconut.NamedTuple("ImageNative", [("value", 'T.Any')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('value',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        value: T.Any  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #42 (line in Coconut source)


if TYPE_CHECKING:  #35 (line in Coconut source)
    ImageData: _coconut.typing.TypeAlias = ImageRaster | ImageRef | ImageNative  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _coconut_union_ImageData.__union_variants__ = (ImageRaster, ImageRef, ImageNative)  #35 (line in Coconut source)
    _coconut_union_ImageData.__union__ = _coconut_union_ImageData  #35 (line in Coconut source)
    ImageData = _coconut_union_ImageData  #35 (line in Coconut source)

class DImage(_coconut.NamedTuple("DImage", [("image", 'ImageData'), ("width", 'int'), ("height", 'int'), ("transformation", 'Transformation')])):  #45 (line in Coconut source)
    """
    data DImage n t = DImage (ImageData t) Int Int (Transformation V2 n)
    """  #53 (line in Coconut source)

    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('image', 'width', 'height', 'transformation')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        image: ImageData  #45 (line in Coconut source)
        width: int  #45 (line in Coconut source)
        height: int  #45 (line in Coconut source)
        transformation: Transformation  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (image, width, height, transformation,) = _coconut.data_field_getters(4)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    def __new__(cls,  #45 (line in Coconut source)
        image: ImageData,  #46 (line in Coconut source)
        width: int,  #47 (line in Coconut source)
        height: int,  #48 (line in Coconut source)
        transformation: Transformation=identity):  #49 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (image, width, height, transformation))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #45 (line in Coconut source)
        _field_defaults = {"transformation": __new__.__defaults__[0]}  #45 (line in Coconut source)

    @_coconut_tco  #55 (line in Coconut source)
    def __transform__(self, t: Transformation) -> DImage:  #55 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(transformation=t.__mappend__(self.transformation))  #56 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('image', 'width', 'height', 'transformation'))  #56 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def image(img: DImage) -> QDiagram:  #59 (line in Coconut source)
    """
    image :: DImage n a -> QDiagram b V2 n Any
    -- with the origin in its middle
    """  #63 (line in Coconut source)
    box = rect(img.width, img.height)  #64 (line in Coconut source)
    w, h = img.width / 2, img.height / 2  #65 (line in Coconut source)
    return _coconut_tail_call_of(mkQD)(  #66 (line in Coconut source)
        img,  #67 (line in Coconut source)
        getEnvelope(box),  #68 (line in Coconut source)
        getTrace(box),  #69 (line in Coconut source)
        q=Query(lambda p: Any(abs(p.unP.x) <= w and abs(p.unP.y) <= h)))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(image)  #59 (line in Coconut source)


_no_size = ValueError("Diagrams.TwoD.Image: not a PNG, JPEG, GIF, or WebP file")  #74 (line in Coconut source)


def _measured(contents: bytes) -> (_coconut.typing.Tuple[str, int, int]):  #77 (line in Coconut source)
    """An image's MIME type, width, and height."""  #78 (line in Coconut source)
    if contents.startswith(b"\x89PNG\r\n\x1a\n"):  #79 (line in Coconut source)
        return ("image/png", *_struct.unpack(">II", contents[16:24]))  #80 (line in Coconut source)
    if contents.startswith((b"GIF87a", b"GIF89a")):  #81 (line in Coconut source)
        return ("image/gif", *_struct.unpack("<HH", contents[6:10]))  #82 (line in Coconut source)
    if contents.startswith(b"\xff\xd8"):  #83 (line in Coconut source)
        return ("image/jpeg", *_jpeg_size(contents, 2))  #84 (line in Coconut source)
    if contents[:4] == b"RIFF" and contents[8:12] == b"WEBP":  #85 (line in Coconut source)
        return ("image/webp", *_webp_size(contents[12:16], contents[20:30]))  #86 (line in Coconut source)
    raise _no_size  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_measured)  #77 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _jpeg_size(contents: bytes, at: int) -> (_coconut.typing.Tuple[int, int]):  #90 (line in Coconut source)
    """The size in the first segment that starts a frame."""  #91 (line in Coconut source)
    while True:  #90 (line in Coconut source)
        marker, length = _struct.unpack(">HH", contents[at:at + 4])  #92 (line in Coconut source)
        if 0xFFC0 <= marker <= 0xFFCF and marker not in (0xFFC4, 0xFFC8, 0xFFCC):  #93 (line in Coconut source)
            height, width = _struct.unpack(">HH", contents[at + 5:at + 9])  #94 (line in Coconut source)
            return (width, height)  #95 (line in Coconut source)
        try:  #96 (line in Coconut source)
            _coconut_tre_check_0 = _jpeg_size is _coconut_recursive_func_0  #96 (line in Coconut source)
        except _coconut.NameError:  #96 (line in Coconut source)
            _coconut_tre_check_0 = False  #96 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #96 (line in Coconut source)
            (contents, at,) = (contents, at + 1 if marker == 0xFFFF else at + 2 + length,)  #96 (line in Coconut source)
            continue  #96 (line in Coconut source)
        else:  #96 (line in Coconut source)
            return _coconut_tail_call_of(_jpeg_size)(contents, at + 1 if marker == 0xFFFF else at + 2 + length)  #96 (line in Coconut source)
        return None  #90 (line in Coconut source)


_coconut_recursive_func_0 = _jpeg_size  #90 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_jpeg_size)  #90 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    def _webp_size(kind: bytes, chunk: bytes) -> (_coconut.typing.Tuple[int, int]):  #99 (line in Coconut source)

        if _coconut.bool():  #102 (line in Coconut source)
            return (1 + int.from_bytes(chunk[4:7], "little"),  #102 (line in Coconut source)
                1 + int.from_bytes(chunk[7:10], "little"))  #103 (line in Coconut source)
        if _coconut.bool():  #105 (line in Coconut source)
            bits = int.from_bytes(chunk[1:5], "little")  #106 (line in Coconut source)
            return (1 + (bits & 0x3FFF), 1 + (bits >> 14 & 0x3FFF))  #107 (line in Coconut source)
        width, height = _struct.unpack("<HH", chunk[6:10])  #109 (line in Coconut source)
        return (width & 0x3FFF, height & 0x3FFF)  #110 (line in Coconut source)


else:  #99 (line in Coconut source)
    @_coconut_match_params('1 kind, chunk', {"kind": 'bytes', "chunk": 'bytes', "return": '(_coconut.typing.Tuple[int, int])'})  #99 (line in Coconut source)
    def _webp_size(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #99 (line in Coconut source)
        if not _coconut_match_check_0:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("chunk" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                if _coconut_match_args[0] == b"VP8X":  #101 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunk")  #101 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_match_temp_0  #101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                        _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #101 (line in Coconut source)

                return (1 + int.from_bytes(chunk[4:7], "little"),  #102 (line in Coconut source)
                    1 + int.from_bytes(chunk[7:10], "little"))  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("chunk" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                if _coconut_match_args[0] == b"VP8L":  #105 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunk")  #105 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_match_temp_1  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #105 (line in Coconut source)

                bits = int.from_bytes(chunk[1:5], "little")  #106 (line in Coconut source)
                return (1 + (bits & 0x3FFF), 1 + (bits >> 14 & 0x3FFF))  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("chunk" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunk")  #108 (line in Coconut source)
                _coconut_match_set_name_chunk = _coconut_match_temp_2  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #108 (line in Coconut source)

                width, height = _struct.unpack("<HH", chunk[6:10])  #109 (line in Coconut source)
                return (width & 0x3FFF, height & 0x3FFF)  #110 (line in Coconut source)



        if _coconut_match_check_0 is False:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _webp_size', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)




@_coconut_tco  #113 (line in Coconut source)
def loadImageEmbBS(contents: bytes) -> Either[str, DImage]:  #113 (line in Coconut source)
    """
    loadImageEmbBS :: ByteString -> Either String (DImage n Embedded)
    """  #116 (line in Coconut source)
    _coconut_case_match_to_0 = safe_call(_measured, contents)  #117 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Expected)  #118 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #118 (line in Coconut source)
        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #118 (line in Coconut source)
            _coconut_match_set_name_mime = _coconut.unmatched  #118 (line in Coconut source)
            _coconut_match_set_name_w = _coconut.unmatched  #118 (line in Coconut source)
            _coconut_match_set_name_h = _coconut.unmatched  #118 (line in Coconut source)
            mime = _coconut.unmatched  #118 (line in Coconut source)
            w = _coconut.unmatched  #118 (line in Coconut source)
            h = _coconut.unmatched  #118 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Expected)):  #118 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 0, ('result', 'error'))  # type: _coconut_matched_fields  #118 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #118 (line in Coconut source)
                _coconut_match_temp_4 = _coconut.getattr(_coconut_case_match_to_0, 'result', _coconut_sentinel)  #118 (line in Coconut source)
                _coconut_match_temp_5 = _coconut.getattr(_coconut_case_match_to_0, 'error', _coconut_sentinel)  #118 (line in Coconut source)
                if (_coconut_match_temp_4 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 3) and (_coconut_match_temp_5 is not _coconut_sentinel) and (_coconut_match_temp_5 is None):  #118 (line in Coconut source)
                    _coconut_match_set_name_mime = _coconut_match_temp_4[0]  #118 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_4[1]  #118 (line in Coconut source)
                    _coconut_match_set_name_h = _coconut_match_temp_4[2]  #118 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #118 (line in Coconut source)
        if _coconut_case_match_check_0:  #118 (line in Coconut source)
            mime = _coconut_match_set_name_mime  #118 (line in Coconut source)
            w = _coconut_match_set_name_w  #118 (line in Coconut source)
            h = _coconut_match_set_name_h  #118 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #118 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Expected(result=(mime, w, h), error=None)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #118 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #118 (line in Coconut source)
            DImage(ImageRaster(contents, mime), w, h))  #119 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #121 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #121 (line in Coconut source)
                _coconut_match_set_name_error = _coconut.unmatched  #121 (line in Coconut source)
                error = _coconut.unmatched  #121 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Expected)):  #121 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 0, ('error',))  # type: _coconut_matched_fields  #121 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #121 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut.getattr(_coconut_case_match_to_0, 'error', _coconut_sentinel)  #121 (line in Coconut source)
                    if _coconut_match_temp_7 is not _coconut_sentinel:  #121 (line in Coconut source)
                        _coconut_match_set_name_error = _coconut_match_temp_7  #121 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_case_match_check_0:  #121 (line in Coconut source)
                error = _coconut_match_set_name_error  #121 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #121 (line in Coconut source)
            return _coconut_tail_call_of(Left)(str(error))  #121 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #117 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Expected, 2)[0] or Expected):  #117 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Expected)(_coconut_case_match_to_0))[1]  #117 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Expected)(_coconut_case_match_to_0))[0]  #117 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 is None:  #117 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 3 or _coconut_exhaustiveness_field_1 is None:  #117 (line in Coconut source)
                        _coconut.match_already_handled()  #117 (line in Coconut source)
                    else:  #117 (line in Coconut source)
                        if _coconut.MYPY:  #117 (line in Coconut source)
                            assert _coconut_exhaustiveness_field_1 is not None  #117 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #117 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #117 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #117 (line in Coconut source)
                    _coconut.match_already_handled()  #117 (line in Coconut source)
            else:  #117 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #117 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #117 (line in Coconut source)

    raise _coconut_MatchError('match safe_call(_measured, contents):', _coconut_case_match_to_0)  #117 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadImageEmbBS)  #113 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def loadImageEmb(path: str) -> IO[Either[str, DImage]]:  #124 (line in Coconut source)
    """
    loadImageEmb :: FilePath -> IO (Either String (DImage n Embedded))
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(_loaded)(loadImageEmbBS, path)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadImageEmb)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def loadImageExt(path: str) -> IO[Either[str, DImage]]:  #131 (line in Coconut source)
    """
    loadImageExt :: FilePath -> IO (Either String (DImage n External))
    -- which has to be there, to find how large it is
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(_loaded)(  #136 (line in Coconut source)
        lambda contents: loadImageEmbBS(contents).__fmap__(  #137 (line in Coconut source)
            lambda img: img._replace(image=ImageRef(path))),  #138 (line in Coconut source)
        path)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadImageExt)  #131 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _loaded(func: _coconut.typing.Callable[[bytes], Either[str, DImage]], path: str) -> IO[Either[str, DImage]]:  #144 (line in Coconut source)
    return _coconut_tail_call_of(try_(readFile(path), OSError).__fmap__)(_coconut_lambda_partial(either, lambda e: Left(str(e)), func))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loaded)  #144 (line in Coconut source)


def uncheckedImageRef(path: str, w: int, h: int) -> DImage:  #148 (line in Coconut source)
    """
    uncheckedImageRef :: FilePath -> Int -> Int -> DImage n External
    -- a path or URL, without looking at what's there
    """  #152 (line in Coconut source)
    return DImage(ImageRef(path), w, h)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncheckedImageRef)  #148 (line in Coconut source)


def raster(func: _coconut.typing.Callable[[int, int], _coconut.typing.Union[AlphaColour, Colour]], w: int, h: int) -> DImage:  #156 (line in Coconut source)
    """
    raster :: (Int -> Int -> AlphaColour Double) -> Int -> Int -> DImage n Embedded
    -- from a function of a pixel's column and row, from the top left
    """  #160 (line in Coconut source)
    pixels = b"".join(  #161 (line in Coconut source)
        (b"\x00"  #162 (line in Coconut source)
        + bytes((round(255 * part) for x in range(w) for part in colorToSRGBA(func(x, y))))  #163 (line in Coconut source)
        for y in range(h)))  #164 (line in Coconut source)
    contents = b"".join((  #166 (line in Coconut source)
        b"\x89PNG\r\n\x1a\n",  #167 (line in Coconut source)
        _chunk(b"IHDR", _struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)),  #168 (line in Coconut source)
        _chunk(b"IDAT", _zlib.compress(pixels)),  #169 (line in Coconut source)
        _chunk(b"IEND", b"")))  #170 (line in Coconut source)
    return DImage(ImageRaster(contents, "image/png"), w, h)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raster)  #156 (line in Coconut source)


def _chunk(kind: bytes, data_: bytes) -> bytes:  #175 (line in Coconut source)
    return (_struct.pack(">I", len(data_))  #176 (line in Coconut source)
        + kind  #177 (line in Coconut source)
        + data_  #178 (line in Coconut source)
        + _struct.pack(">I", _zlib.crc32(kind + data_)))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk)  #175 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def rasterDia(func: _coconut.typing.Callable[[int, int], _coconut.typing.Union[AlphaColour, Colour]], w: int, h: int) -> QDiagram:  #183 (line in Coconut source)
    """
    rasterDia :: (Int -> Int -> AlphaColour Double) -> Int -> Int -> QDiagram b V2 n Any
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(image)(raster(func, w, h))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rasterDia)  #183 (line in Coconut source)


__all__ = [  #190 (line in Coconut source)
    "DImage",  #191 (line in Coconut source)
    "ImageData",  #192 (line in Coconut source)
    "ImageRaster",  #193 (line in Coconut source)
    "ImageRef",  #194 (line in Coconut source)
    "ImageNative",  #195 (line in Coconut source)
    "image",  #196 (line in Coconut source)
    "loadImageEmb",  #197 (line in Coconut source)
    "loadImageEmbBS",  #198 (line in Coconut source)
    "loadImageExt",  #199 (line in Coconut source)
    "uncheckedImageRef",  #200 (line in Coconut source)
    "raster",  #201 (line in Coconut source)
    "rasterDia"]  #202 (line in Coconut source)
