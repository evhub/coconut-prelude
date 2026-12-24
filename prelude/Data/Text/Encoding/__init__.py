#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5170b272

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Data/Text/Encoding/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Text.Encoding: converting between Text (str) and ByteStrings (bytes).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import codecs as _codecs  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import mconcat  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.Data.Either import fromExpected  #10 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder as _Builder  #11 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString as _byteString  #11 (line in Coconut source)
from prelude.Data.Text.Encoding.Error import OnDecodeError  #12 (line in Coconut source)
from prelude.Data.Text.Encoding.Error import strictDecode  #12 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import Builder as StrictBuilder  #13 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import fromText  #13 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import toLazyText  #13 (line in Coconut source)


@_coconut_tco  #16 (line in Coconut source)
def encodeUtf8(t: str) -> bytes:  #16 (line in Coconut source)
    """
    encodeUtf8 :: Text -> ByteString
    """  #19 (line in Coconut source)
    return _coconut_tail_call_of(t.encode)("utf-8")  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf8)  #16 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def decodeUtf8(b: bytes) -> str:  #23 (line in Coconut source)
    """
    decodeUtf8 :: ByteString -> Text
    -- raises a UnicodeDecodeError on invalid UTF-8 (see decodeUtf8_)
    """  #27 (line in Coconut source)
    return _coconut_tail_call_of(b.decode)("utf-8")  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8)  #23 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def decodeUtf8_(b: bytes) -> Either[BaseException, str]:  #31 (line in Coconut source)
    """
    decodeUtf8' :: ByteString -> Either UnicodeException Text
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of((fromExpected))(safe_call(decodeUtf8, b))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8_)  #31 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def decodeUtf8Lenient(b: bytes) -> str:  #38 (line in Coconut source)
    """
    decodeUtf8Lenient :: ByteString -> Text
    -- replaces invalid UTF-8 with U+FFFD
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(b.decode)("utf-8", errors="replace")  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8Lenient)  #38 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def encodeUtf16LE(t: str) -> bytes:  #46 (line in Coconut source)
    """
    encodeUtf16LE :: Text -> ByteString
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(t.encode)("utf-16-le")  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf16LE)  #46 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def decodeUtf16LE(b: bytes) -> str:  #53 (line in Coconut source)
    """
    decodeUtf16LE :: ByteString -> Text
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(b.decode)("utf-16-le")  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf16LE)  #53 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def encodeUtf32LE(t: str) -> bytes:  #60 (line in Coconut source)
    """
    encodeUtf32LE :: Text -> ByteString
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(t.encode)("utf-32-le")  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf32LE)  #60 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def decodeUtf32LE(b: bytes) -> str:  #67 (line in Coconut source)
    """
    decodeUtf32LE :: ByteString -> Text
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(b.decode)("utf-32-le")  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf32LE)  #67 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def decodeLatin1(b: bytes) -> str:  #74 (line in Coconut source)
    """
    decodeLatin1 :: ByteString -> Text
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(b.decode)("latin-1")  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeLatin1)  #74 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def decodeASCII(b: bytes) -> str:  #81 (line in Coconut source)
    """
    decodeASCII :: ByteString -> Text
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(b.decode)("ascii")  #85 (line in Coconut source)


# Decoding with a function that says what to do about errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeASCII)  #81 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _pieces(codec: str, on_error: OnDecodeError, bs: bytes, done: T.Tuple[str, ...]) -> str:  #91 (line in Coconut source)
    while True:  #91 (line in Coconut source)
        decoded = safe_call(bs.decode, codec)  #92 (line in Coconut source)
        if not (isinstance)(decoded.error, UnicodeDecodeError):  #93 (line in Coconut source)
            return "".join((*done, decoded.unwrap()))  #94 (line in Coconut source)
        err = T.cast(UnicodeDecodeError, decoded.error)  #95 (line in Coconut source)
        replacement = (maybe)("", ident, on_error(err.reason, Just(bs[err.start])))  #96 (line in Coconut source)
        try:  #97 (line in Coconut source)
            _coconut_tre_check_0 = _pieces is _coconut_recursive_func_0  #97 (line in Coconut source)
        except _coconut.NameError:  #97 (line in Coconut source)
            _coconut_tre_check_0 = False  #97 (line in Coconut source)
        if _coconut_tre_check_0:  #97 (line in Coconut source)
            (codec, on_error, bs, done,) = (codec, on_error, bs[err.end:], (*done, bs[:err.start].decode(codec), replacement),)  #97 (line in Coconut source)
            continue  #97 (line in Coconut source)
        else:  #97 (line in Coconut source)
            return _coconut_tail_call_of(_pieces)(codec, on_error, bs[err.end:], (*done, bs[:err.start].decode(codec), replacement))  #97 (line in Coconut source)
        return None  #91 (line in Coconut source)


_coconut_recursive_func_0 = _pieces  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #91 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def decodeUtf8With(on_error: OnDecodeError, bs: bytes) -> str:  #100 (line in Coconut source)
    """
    decodeUtf8With :: OnDecodeError -> ByteString -> Text
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(_pieces)("utf-8", on_error, bs, ())  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8With)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def decodeUtf16LEWith(on_error: OnDecodeError, bs: bytes) -> str:  #107 (line in Coconut source)
    """
    decodeUtf16LEWith :: OnDecodeError -> ByteString -> Text
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(_pieces)("utf-16-le", on_error, bs, ())  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf16LEWith)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def decodeUtf16BEWith(on_error: OnDecodeError, bs: bytes) -> str:  #114 (line in Coconut source)
    """
    decodeUtf16BEWith :: OnDecodeError -> ByteString -> Text
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(_pieces)("utf-16-be", on_error, bs, ())  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf16BEWith)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def decodeUtf32LEWith(on_error: OnDecodeError, bs: bytes) -> str:  #121 (line in Coconut source)
    """
    decodeUtf32LEWith :: OnDecodeError -> ByteString -> Text
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(_pieces)("utf-32-le", on_error, bs, ())  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf32LEWith)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def decodeUtf32BEWith(on_error: OnDecodeError, bs: bytes) -> str:  #128 (line in Coconut source)
    """
    decodeUtf32BEWith :: OnDecodeError -> ByteString -> Text
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(_pieces)("utf-32-be", on_error, bs, ())  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf32BEWith)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def decodeASCII_(bs: bytes) -> Maybe[str]:  #135 (line in Coconut source)
    """
    decodeASCII' :: ByteString -> Maybe Text
    """  #138 (line in Coconut source)
    if bs.isascii():  #139 (line in Coconut source)
        return _coconut_tail_call_of(Just)(bs.decode("ascii"))  #139 (line in Coconut source)
    return nothing  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeASCII_)  #135 (line in Coconut source)


def decodeASCIIPrefix(bs: bytes) -> (_coconut.typing.Tuple[str, Maybe[(_coconut.typing.Tuple[int, bytes])]]):  #142 (line in Coconut source)
    """
    decodeASCIIPrefix :: ByteString -> (Text, Maybe (Word8, ByteString))
    -- decodes up to the first byte that isn't ASCII, and returns it and what
    --  comes after it
    """  #147 (line in Coconut source)
    _coconut_where_n_0 = next((i for i, b in enumerate(bs) if b >= 0x80), len(bs))  #149 (line in Coconut source)


    return (bs[:_coconut_where_n_0].decode("ascii"), Just((bs[_coconut_where_n_0], bs[_coconut_where_n_0 + 1:])) if _coconut_where_n_0 < len(bs) else nothing)  #148 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeASCIIPrefix)  #142 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def encodeUtf8Builder(t: str) -> _Builder:  #152 (line in Coconut source)
    """
    encodeUtf8Builder :: Text -> ByteString.Builder
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(_byteString)(t.encode("utf-8"))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf8Builder)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def encodeUtf8BuilderEscaped(escape: _coconut.typing.Callable[[int], _Builder], t: str) -> _Builder:  #159 (line in Coconut source)
    """
    encodeUtf8BuilderEscaped :: BoundedPrim Word8 -> Text -> ByteString.Builder
    -- encodes each ASCII character with escape, a function from the
    --  character's byte to a Builder
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(mconcat([escape(b) if b < 0x80 else _byteString(bytes((b,))) for b in t.encode("utf-8")]), _byteString(  #165 (line in Coconut source)
        b""))  #166 (line in Coconut source)


# Decoding UTF-8 that arrives in pieces:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf8BuilderEscaped)  #159 (line in Coconut source)


class Decoding(_coconut.typing.NamedTuple("Decoding", [("text", 'str'), ("undecoded", 'bytes'), ("more", '_coconut.typing.Callable[[bytes], T.Any]')])):  #173 (line in Coconut source)
    """
    data Decoding = Some Text ByteString (ByteString -> Decoding)
    -- the text decoded so far, the bytes at the end that are the start of a
    --  character, and a function that decodes the next piece of input
    """  #178 (line in Coconut source)
    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('text', 'undecoded', 'more')  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        text: str  #173 (line in Coconut source)
        undecoded: bytes  #173 (line in Coconut source)
        more: _coconut.typing.Callable[[bytes], T.Any]  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, undecoded, more,) = _coconut.data_field_getters(3)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)

    def __repr__(self) -> str:  #179 (line in Coconut source)
        return f"Some({self.text!r}, {self.undecoded!r}, _)"  #179 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'undecoded', 'more'))  #179 (line in Coconut source)

Some = Decoding  #182 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def streamDecodeUtf8With(on_error: OnDecodeError, bs: bytes) -> Decoding:  #185 (line in Coconut source)
    """
    streamDecodeUtf8With :: OnDecodeError -> ByteString -> Decoding
    """  #188 (line in Coconut source)
    _coconut_where_n_1 = len(bs) - _incomplete(bs)  #190 (line in Coconut source)


    return _coconut_tail_call_of(Some)(decodeUtf8With(on_error, bs[:_coconut_where_n_1]), bs[_coconut_where_n_1:], lambda more: streamDecodeUtf8With(on_error, bs[_coconut_where_n_1:] + more))  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamDecodeUtf8With)  #185 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def streamDecodeUtf8(bs: bytes) -> Decoding:  #193 (line in Coconut source)
    """
    streamDecodeUtf8 :: ByteString -> Decoding
    -- raises a UnicodeException on invalid UTF-8
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(streamDecodeUtf8With)(strictDecode, bs)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamDecodeUtf8)  #193 (line in Coconut source)


def _incomplete(bs: bytes) -> int:  #201 (line in Coconut source)
    """How many bytes at the end of bs are the start of a character."""  #202 (line in Coconut source)
    return next(  #203 (line in Coconut source)
        (n for n in range(1, min(3, len(bs)) + 1) if not safe_call(_decode_prefix, bs[-n:]).result_or(True)),  #204 (line in Coconut source)
        0)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_incomplete)  #201 (line in Coconut source)


def _decode_prefix(bs: bytes) -> bool:  #209 (line in Coconut source)
    """Whether anything in bs can be decoded (raises an error if nothing ever could be)."""  #210 (line in Coconut source)
    return _codecs.utf_8_decode(bs, "strict", False)[1] > 0  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_prefix)  #209 (line in Coconut source)


class Utf8State(_coconut.typing.NamedTuple("Utf8State", [("undecoded", 'bytes')])):  #214 (line in Coconut source)
    """
    data Utf8State
    -- the start of a character that the next chunk should continue
    """  #218 (line in Coconut source)


#: startUtf8State :: Utf8State
    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ('undecoded',)  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        undecoded: bytes  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (undecoded,) = _coconut.data_field_getters(1)  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('undecoded',))  #214 (line in Coconut source)

startUtf8State: Utf8State = Utf8State(b"")  #222 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #222 (line in Coconut source)


def validateUtf8More(state: Utf8State, bs: bytes) -> (_coconut.typing.Tuple[int, Maybe[Utf8State]]):  #225 (line in Coconut source)
    """
    validateUtf8More :: Utf8State -> ByteString -> (Int, Maybe Utf8State)
    -- how much of bs is valid (negative if a character started in an earlier
    --  chunk isn't), and the state to go on from, unless what comes next is
    --  invalid
    """  #231 (line in Coconut source)
    _coconut_where_whole_0 = state.undecoded + bs  #236 (line in Coconut source)
    _coconut_where_n_2 = _valid_length(_coconut_where_whole_0)  #237 (line in Coconut source)


    return (  #232 (line in Coconut source)
        _coconut_where_n_2 - len(state.undecoded),  #233 (line in Coconut source)
        Just(Utf8State(_coconut_where_whole_0[_coconut_where_n_2:])) if _coconut_where_n_2 + _incomplete(_coconut_where_whole_0) == len(_coconut_where_whole_0) else nothing)  #234 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateUtf8More)  #225 (line in Coconut source)


def _valid_length(bs: bytes) -> int:  #240 (line in Coconut source)
    _coconut_where_error_0 = safe_call(bs.decode, "utf-8").error  #242 (line in Coconut source)


    return _coconut_where_error_0.start if (isinstance)(_coconut_where_error_0, UnicodeDecodeError) else len(bs)  #241 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_valid_length)  #240 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def validateUtf8Chunk(bs: bytes) -> (_coconut.typing.Tuple[int, Maybe[Utf8State]]):  #245 (line in Coconut source)
    """
    validateUtf8Chunk :: ByteString -> (Int, Maybe Utf8State)
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(validateUtf8More)(startUtf8State, bs)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateUtf8Chunk)  #245 (line in Coconut source)


def decodeUtf8More(state: Utf8State, bs: bytes) -> (_coconut.typing.Tuple[StrictBuilder, bytes, Maybe[Utf8State]]):  #252 (line in Coconut source)
    """
    decodeUtf8More :: Utf8State -> ByteString -> (StrictBuilder, ByteString, Maybe Utf8State)
    -- the text decoded, what's left of bs, and the state to go on from,
    --  unless what's left is invalid
    """  #257 (line in Coconut source)
    _coconut_where_whole_1 = state.undecoded + bs  #259 (line in Coconut source)
    _coconut_where_n_3 = _valid_length(_coconut_where_whole_1)  #260 (line in Coconut source)
    _coconut_where_new_state_0 = validateUtf8More(state, bs)[1]  #261 (line in Coconut source)


    return (textToStrictBuilder(_coconut_where_whole_1[:_coconut_where_n_3].decode("utf-8")), _coconut_where_whole_1[max(_coconut_where_n_3, len(state.undecoded)):] if _coconut_where_n_3 else bs, _coconut_where_new_state_0)  #258 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8More)  #252 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def decodeUtf8Chunk(bs: bytes) -> (_coconut.typing.Tuple[StrictBuilder, bytes, Maybe[Utf8State]]):  #264 (line in Coconut source)
    """
    decodeUtf8Chunk :: ByteString -> (StrictBuilder, ByteString, Maybe Utf8State)
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(decodeUtf8More)(startUtf8State, bs)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8Chunk)  #264 (line in Coconut source)


StrictTextBuilder = StrictBuilder  #271 (line in Coconut source)

#: textToStrictBuilder :: Text -> StrictBuilder
textToStrictBuilder = fromText  #274 (line in Coconut source)
#: strictBuilderToText :: StrictBuilder -> Text
strictBuilderToText = toLazyText  #276 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def encodeUtf16BE(t: str) -> bytes:  #279 (line in Coconut source)
    """
    encodeUtf16BE :: Text -> ByteString
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(t.encode)("utf-16-be")  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf16BE)  #279 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def decodeUtf16BE(b: bytes) -> str:  #286 (line in Coconut source)
    """
    decodeUtf16BE :: ByteString -> Text
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(b.decode)("utf-16-be")  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf16BE)  #286 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def encodeUtf32BE(t: str) -> bytes:  #293 (line in Coconut source)
    """
    encodeUtf32BE :: Text -> ByteString
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(t.encode)("utf-32-be")  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf32BE)  #293 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def decodeUtf32BE(b: bytes) -> str:  #300 (line in Coconut source)
    """
    decodeUtf32BE :: ByteString -> Text
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(b.decode)("utf-32-be")  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf32BE)  #300 (line in Coconut source)


__all__ = [  #307 (line in Coconut source)
    "encodeUtf8",  #308 (line in Coconut source)
    "decodeUtf8",  #309 (line in Coconut source)
    "decodeUtf8_",  #310 (line in Coconut source)
    "decodeUtf8Lenient",  #311 (line in Coconut source)
    "encodeUtf16LE",  #312 (line in Coconut source)
    "decodeUtf16LE",  #313 (line in Coconut source)
    "encodeUtf32LE",  #314 (line in Coconut source)
    "decodeUtf32LE",  #315 (line in Coconut source)
    "decodeLatin1",  #316 (line in Coconut source)
    "decodeASCII",  #317 (line in Coconut source)
    "decodeUtf8With",  #318 (line in Coconut source)
    "decodeUtf16LEWith",  #319 (line in Coconut source)
    "decodeUtf16BEWith",  #320 (line in Coconut source)
    "decodeUtf32LEWith",  #321 (line in Coconut source)
    "decodeUtf32BEWith",  #322 (line in Coconut source)
    "decodeUtf16BE",  #323 (line in Coconut source)
    "decodeUtf32BE",  #324 (line in Coconut source)
    "encodeUtf16BE",  #325 (line in Coconut source)
    "encodeUtf32BE",  #326 (line in Coconut source)
    "encodeUtf8Builder",  #327 (line in Coconut source)
    "encodeUtf8BuilderEscaped",  #328 (line in Coconut source)
    "decodeASCII_",  #329 (line in Coconut source)
    "decodeASCIIPrefix",  #330 (line in Coconut source)
    "Decoding",  #331 (line in Coconut source)
    "Some",  #332 (line in Coconut source)
    "streamDecodeUtf8",  #333 (line in Coconut source)
    "streamDecodeUtf8With",  #334 (line in Coconut source)
    "validateUtf8Chunk",  #335 (line in Coconut source)
    "Utf8State",  #336 (line in Coconut source)
    "startUtf8State",  #337 (line in Coconut source)
    "validateUtf8More",  #338 (line in Coconut source)
    "decodeUtf8Chunk",  #339 (line in Coconut source)
    "decodeUtf8More",  #340 (line in Coconut source)
    "StrictBuilder",  #341 (line in Coconut source)
    "StrictTextBuilder",  #342 (line in Coconut source)
    "textToStrictBuilder",  #343 (line in Coconut source)
    "strictBuilderToText"]  #344 (line in Coconut source)
