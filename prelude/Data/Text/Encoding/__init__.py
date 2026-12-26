#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x34f02b5b

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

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
from prelude.Data.Text.Encoding.Error import OnDecodeError  #15 (line in Coconut source)
from prelude.Data.Text.Encoding.Error import strictDecode  #15 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import Builder as StrictBuilder  #16 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import fromText  #16 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import toLazyText  #16 (line in Coconut source)


@_coconut_tco  #19 (line in Coconut source)
def encodeUtf8(t: str) -> bytes:  #19 (line in Coconut source)
    """
    encodeUtf8 :: Text -> ByteString
    """  #22 (line in Coconut source)
    return _coconut_tail_call_of(t.encode)("utf-8")  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf8)  #19 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def decodeUtf8(b: bytes) -> str:  #26 (line in Coconut source)
    """
    decodeUtf8 :: ByteString -> Text
    -- raises a UnicodeDecodeError on invalid UTF-8 (see decodeUtf8_)
    """  #30 (line in Coconut source)
    return _coconut_tail_call_of(b.decode)("utf-8")  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8)  #26 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def decodeUtf8_(b: bytes) -> Either[BaseException, str]:  #34 (line in Coconut source)
    """
    decodeUtf8' :: ByteString -> Either UnicodeException Text
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of((fromExpected))(safe_call(decodeUtf8, b))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8_)  #34 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def decodeUtf8Lenient(b: bytes) -> str:  #41 (line in Coconut source)
    """
    decodeUtf8Lenient :: ByteString -> Text
    -- replaces invalid UTF-8 with U+FFFD
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(b.decode)("utf-8", errors="replace")  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8Lenient)  #41 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def encodeUtf16LE(t: str) -> bytes:  #49 (line in Coconut source)
    """
    encodeUtf16LE :: Text -> ByteString
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(t.encode)("utf-16-le")  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf16LE)  #49 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def decodeUtf16LE(b: bytes) -> str:  #56 (line in Coconut source)
    """
    decodeUtf16LE :: ByteString -> Text
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(b.decode)("utf-16-le")  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf16LE)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def encodeUtf32LE(t: str) -> bytes:  #63 (line in Coconut source)
    """
    encodeUtf32LE :: Text -> ByteString
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(t.encode)("utf-32-le")  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf32LE)  #63 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def decodeUtf32LE(b: bytes) -> str:  #70 (line in Coconut source)
    """
    decodeUtf32LE :: ByteString -> Text
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(b.decode)("utf-32-le")  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf32LE)  #70 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def decodeLatin1(b: bytes) -> str:  #77 (line in Coconut source)
    """
    decodeLatin1 :: ByteString -> Text
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(b.decode)("latin-1")  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeLatin1)  #77 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def decodeASCII(b: bytes) -> str:  #84 (line in Coconut source)
    """
    decodeASCII :: ByteString -> Text
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(b.decode)("ascii")  #88 (line in Coconut source)


# Decoding with a function that says what to do about errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeASCII)  #84 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _pieces(  #94 (line in Coconut source)
    codec: str,  #95 (line in Coconut source)
    on_error: OnDecodeError,  #96 (line in Coconut source)
    bs: bytes,  #97 (line in Coconut source)
    done: T.Tuple[str, ...]  #98 (line in Coconut source)
    ) -> str:  #99 (line in Coconut source)
    while True:  #94 (line in Coconut source)
        decoded = safe_call(bs.decode, codec)  #100 (line in Coconut source)
        if not (isinstance)(decoded.error, UnicodeDecodeError):  #101 (line in Coconut source)
            return "".join((*done, decoded.unwrap()))  #102 (line in Coconut source)
        err = T.cast(UnicodeDecodeError, decoded.error)  #103 (line in Coconut source)
        replacement = (maybe)("", ident, on_error(err.reason, Just(bs[err.start])))  #104 (line in Coconut source)
        try:  #105 (line in Coconut source)
            _coconut_tre_check_0 = _pieces is _coconut_recursive_func_0  #105 (line in Coconut source)
        except _coconut.NameError:  #105 (line in Coconut source)
            _coconut_tre_check_0 = False  #105 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #105 (line in Coconut source)
            (codec, on_error, bs, done,) = (  #105 (line in Coconut source)
                codec,  #106 (line in Coconut source)
                on_error,  #107 (line in Coconut source)
                bs[err.end:],  #108 (line in Coconut source)
                (*done, bs[:err.start].decode(codec), replacement),)  #109 (line in Coconut source)
            continue  #105 (line in Coconut source)
        else:  #105 (line in Coconut source)
            return _coconut_tail_call_of(_pieces)(  #105 (line in Coconut source)
                codec,  #106 (line in Coconut source)
                on_error,  #107 (line in Coconut source)
                bs[err.end:],  #108 (line in Coconut source)
                (*done, bs[:err.start].decode(codec), replacement))  #109 (line in Coconut source)
        return None  #94 (line in Coconut source)


_coconut_recursive_func_0 = _pieces  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #94 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def decodeUtf8With(on_error: OnDecodeError, bs: bytes) -> str:  #113 (line in Coconut source)
    """
    decodeUtf8With :: OnDecodeError -> ByteString -> Text
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(_pieces)("utf-8", on_error, bs, ())  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8With)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def decodeUtf16LEWith(on_error: OnDecodeError, bs: bytes) -> str:  #120 (line in Coconut source)
    """
    decodeUtf16LEWith :: OnDecodeError -> ByteString -> Text
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(_pieces)("utf-16-le", on_error, bs, ())  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf16LEWith)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def decodeUtf16BEWith(on_error: OnDecodeError, bs: bytes) -> str:  #127 (line in Coconut source)
    """
    decodeUtf16BEWith :: OnDecodeError -> ByteString -> Text
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(_pieces)("utf-16-be", on_error, bs, ())  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf16BEWith)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def decodeUtf32LEWith(on_error: OnDecodeError, bs: bytes) -> str:  #134 (line in Coconut source)
    """
    decodeUtf32LEWith :: OnDecodeError -> ByteString -> Text
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(_pieces)("utf-32-le", on_error, bs, ())  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf32LEWith)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def decodeUtf32BEWith(on_error: OnDecodeError, bs: bytes) -> str:  #141 (line in Coconut source)
    """
    decodeUtf32BEWith :: OnDecodeError -> ByteString -> Text
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(_pieces)("utf-32-be", on_error, bs, ())  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf32BEWith)  #141 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def decodeASCII_(bs: bytes) -> Maybe[str]:  #148 (line in Coconut source)
    """
    decodeASCII' :: ByteString -> Maybe Text
    """  #151 (line in Coconut source)
    if bs.isascii():  #152 (line in Coconut source)
        return _coconut_tail_call_of(Just)(bs.decode("ascii"))  #152 (line in Coconut source)
    return nothing  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeASCII_)  #148 (line in Coconut source)


def decodeASCIIPrefix(bs: bytes) -> (_coconut.typing.Tuple[str, Maybe[(_coconut.typing.Tuple[int, bytes])]]):  #155 (line in Coconut source)
    """
    decodeASCIIPrefix :: ByteString -> (Text, Maybe (Word8, ByteString))
    -- decodes up to the first byte that isn't ASCII, and returns it and what
    --  comes after it
    """  #160 (line in Coconut source)
    _coconut_where_n_0 = next((i for i, b in enumerate(bs) if b >= 0x80), len(bs))  #164 (line in Coconut source)


    return (  #161 (line in Coconut source)
        bs[:_coconut_where_n_0].decode("ascii"), Just((bs[_coconut_where_n_0], bs[_coconut_where_n_0 + 1:])) if _coconut_where_n_0 < len(bs) else nothing)  #162 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeASCIIPrefix)  #155 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def encodeUtf8Builder(t: str) -> _Builder:  #167 (line in Coconut source)
    """
    encodeUtf8Builder :: Text -> ByteString.Builder
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(_byteString)(t.encode("utf-8"))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf8Builder)  #167 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def encodeUtf8BuilderEscaped(escape: _coconut.typing.Callable[[int], _Builder], t: str) -> _Builder:  #174 (line in Coconut source)
    """
    encodeUtf8BuilderEscaped :: BoundedPrim Word8 -> Text -> ByteString.Builder
    -- encodes each ASCII character with escape, a function from the
    --  character's byte to a Builder
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(mconcat([escape(b) if b < 0x80 else _byteString(bytes((b,))) for b in t.encode("utf-8")]), _byteString(  #180 (line in Coconut source)
        b""))  #181 (line in Coconut source)


# Decoding UTF-8 that arrives in pieces:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf8BuilderEscaped)  #174 (line in Coconut source)


class Decoding(_coconut.NamedTuple("Decoding", [("text", 'str'), ("undecoded", 'bytes'), ("more", '_coconut.typing.Callable[[bytes], T.Any]')])):  #188 (line in Coconut source)
    """
    data Decoding = Some Text ByteString (ByteString -> Decoding)
    -- the text decoded so far, the bytes at the end that are the start of a
    --  character, and a function that decodes the next piece of input
    """  #193 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ('text', 'undecoded', 'more')  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        text: str  #188 (line in Coconut source)
        undecoded: bytes  #188 (line in Coconut source)
        more: _coconut.typing.Callable[[bytes], T.Any]  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, undecoded, more,) = _coconut.data_field_getters(3)  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)

    def __repr__(self) -> str:  #194 (line in Coconut source)
        return f"Some({self.text!r}, {self.undecoded!r}, _)"  #194 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'undecoded', 'more'))  #194 (line in Coconut source)

Some = Decoding  #197 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def streamDecodeUtf8With(on_error: OnDecodeError, bs: bytes) -> Decoding:  #200 (line in Coconut source)
    """
    streamDecodeUtf8With :: OnDecodeError -> ByteString -> Decoding
    """  #203 (line in Coconut source)
    _coconut_where_n_1 = len(bs) - _incomplete(bs)  #209 (line in Coconut source)


    return _coconut_tail_call_of(Some)(  #204 (line in Coconut source)
        decodeUtf8With(on_error, bs[:_coconut_where_n_1]),  #205 (line in Coconut source)
        bs[_coconut_where_n_1:],  #206 (line in Coconut source)
        lambda more: streamDecodeUtf8With(on_error, bs[_coconut_where_n_1:] + more))  #207 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamDecodeUtf8With)  #200 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def streamDecodeUtf8(bs: bytes) -> Decoding:  #212 (line in Coconut source)
    """
    streamDecodeUtf8 :: ByteString -> Decoding
    -- raises a UnicodeException on invalid UTF-8
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(streamDecodeUtf8With)(strictDecode, bs)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamDecodeUtf8)  #212 (line in Coconut source)


def _incomplete(bs: bytes) -> int:  #220 (line in Coconut source)
    """How many bytes at the end of bs are the start of a character."""  #221 (line in Coconut source)
    return next((  #222 (line in Coconut source)
            n  #224 (line in Coconut source)
            for n in range(1, min(3, len(bs)) + 1)  #225 (line in Coconut source)
            if not safe_call(_decode_prefix, bs[-n:]).result_or(True)),  #226 (line in Coconut source)
        0)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_incomplete)  #220 (line in Coconut source)


def _decode_prefix(bs: bytes) -> bool:  #232 (line in Coconut source)
    """Whether anything in bs can be decoded (raises an error if nothing ever could be)."""  #233 (line in Coconut source)
    return _codecs.utf_8_decode(bs, "strict", False)[1] > 0  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_prefix)  #232 (line in Coconut source)


class Utf8State(_coconut.NamedTuple("Utf8State", [("undecoded", 'bytes')])):  #237 (line in Coconut source)
    """
    data Utf8State
    -- the start of a character that the next chunk should continue
    """  #241 (line in Coconut source)


    #: startUtf8State :: Utf8State
    __slots__ = ()  #237 (line in Coconut source)
    _coconut_is_data = True  #237 (line in Coconut source)
    __match_args__ = ('undecoded',)  #237 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #237 (line in Coconut source)
    def __eq__(self, other):  #237 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #237 (line in Coconut source)
    def __hash__(self):  #237 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #237 (line in Coconut source)
    if not TYPE_CHECKING:  #237 (line in Coconut source)
        undecoded: bytes  #237 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #237 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #237 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #237 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #237 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #237 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (undecoded,) = _coconut.data_field_getters(1)  #237 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #237 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('undecoded',))  #237 (line in Coconut source)

startUtf8State: Utf8State = Utf8State(b"")  #245 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #245 (line in Coconut source)


def validateUtf8More(state: Utf8State, bs: bytes) -> (_coconut.typing.Tuple[int, Maybe[Utf8State]]):  #248 (line in Coconut source)
    """
    validateUtf8More :: Utf8State -> ByteString -> (Int, Maybe Utf8State)
    -- how much of bs is valid (negative if a character started in an earlier
    --  chunk isn't), and the state to go on from, unless what comes next is
    --  invalid
    """  #254 (line in Coconut source)
    _coconut_where_whole_0 = state.undecoded + bs  #259 (line in Coconut source)
    _coconut_where_n_2 = _valid_length(_coconut_where_whole_0)  #260 (line in Coconut source)


    return (  #255 (line in Coconut source)
        _coconut_where_n_2 - len(state.undecoded),  #256 (line in Coconut source)
        Just(Utf8State(_coconut_where_whole_0[_coconut_where_n_2:])) if _coconut_where_n_2 + _incomplete(_coconut_where_whole_0) == len(_coconut_where_whole_0) else nothing)  #257 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateUtf8More)  #248 (line in Coconut source)


def _valid_length(bs: bytes) -> int:  #263 (line in Coconut source)
    _coconut_where_error_0 = safe_call(bs.decode, "utf-8").error  #265 (line in Coconut source)


    return _coconut_where_error_0.start if (isinstance)(_coconut_where_error_0, UnicodeDecodeError) else len(bs)  #264 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_valid_length)  #263 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def validateUtf8Chunk(bs: bytes) -> (_coconut.typing.Tuple[int, Maybe[Utf8State]]):  #268 (line in Coconut source)
    """
    validateUtf8Chunk :: ByteString -> (Int, Maybe Utf8State)
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(validateUtf8More)(startUtf8State, bs)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateUtf8Chunk)  #268 (line in Coconut source)


def decodeUtf8More(  #275 (line in Coconut source)
    state: Utf8State,  #276 (line in Coconut source)
    bs: bytes) -> (  #277 (line in Coconut source)
    _coconut.typing.Tuple[StrictBuilder, bytes, Maybe[Utf8State]]):  #278 (line in Coconut source)
    """
    decodeUtf8More :: Utf8State -> ByteString -> (StrictBuilder, ByteString, Maybe Utf8State)
    -- the text decoded, what's left of bs, and the state to go on from,
    --  unless what's left is invalid
    """  #283 (line in Coconut source)
    _coconut_where_whole_1 = state.undecoded + bs  #289 (line in Coconut source)
    _coconut_where_n_3 = _valid_length(_coconut_where_whole_1)  #290 (line in Coconut source)
    _coconut_where_new_state_0 = validateUtf8More(state, bs)[1]  #291 (line in Coconut source)


    return (  #284 (line in Coconut source)
        textToStrictBuilder(_coconut_where_whole_1[:_coconut_where_n_3].decode("utf-8")),  #285 (line in Coconut source)
        _coconut_where_whole_1[max(_coconut_where_n_3, len(state.undecoded)):] if _coconut_where_n_3 else bs, _coconut_where_new_state_0)  #286 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8More)  #275 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def decodeUtf8Chunk(bs: bytes) -> (_coconut.typing.Tuple[StrictBuilder, bytes, Maybe[Utf8State]]):  #294 (line in Coconut source)
    """
    decodeUtf8Chunk :: ByteString -> (StrictBuilder, ByteString, Maybe Utf8State)
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(decodeUtf8More)(startUtf8State, bs)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8Chunk)  #294 (line in Coconut source)


StrictTextBuilder = StrictBuilder  #301 (line in Coconut source)

#: textToStrictBuilder :: Text -> StrictBuilder
textToStrictBuilder = fromText  #304 (line in Coconut source)
#: strictBuilderToText :: StrictBuilder -> Text
strictBuilderToText = toLazyText  #306 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def encodeUtf16BE(t: str) -> bytes:  #309 (line in Coconut source)
    """
    encodeUtf16BE :: Text -> ByteString
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(t.encode)("utf-16-be")  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf16BE)  #309 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def decodeUtf16BE(b: bytes) -> str:  #316 (line in Coconut source)
    """
    decodeUtf16BE :: ByteString -> Text
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(b.decode)("utf-16-be")  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf16BE)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def encodeUtf32BE(t: str) -> bytes:  #323 (line in Coconut source)
    """
    encodeUtf32BE :: Text -> ByteString
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(t.encode)("utf-32-be")  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf32BE)  #323 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def decodeUtf32BE(b: bytes) -> str:  #330 (line in Coconut source)
    """
    decodeUtf32BE :: ByteString -> Text
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(b.decode)("utf-32-be")  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf32BE)  #330 (line in Coconut source)


__all__ = [  #337 (line in Coconut source)
    "encodeUtf8",  #338 (line in Coconut source)
    "decodeUtf8",  #339 (line in Coconut source)
    "decodeUtf8_",  #340 (line in Coconut source)
    "decodeUtf8Lenient",  #341 (line in Coconut source)
    "encodeUtf16LE",  #342 (line in Coconut source)
    "decodeUtf16LE",  #343 (line in Coconut source)
    "encodeUtf32LE",  #344 (line in Coconut source)
    "decodeUtf32LE",  #345 (line in Coconut source)
    "decodeLatin1",  #346 (line in Coconut source)
    "decodeASCII",  #347 (line in Coconut source)
    "decodeUtf8With",  #348 (line in Coconut source)
    "decodeUtf16LEWith",  #349 (line in Coconut source)
    "decodeUtf16BEWith",  #350 (line in Coconut source)
    "decodeUtf32LEWith",  #351 (line in Coconut source)
    "decodeUtf32BEWith",  #352 (line in Coconut source)
    "decodeUtf16BE",  #353 (line in Coconut source)
    "decodeUtf32BE",  #354 (line in Coconut source)
    "encodeUtf16BE",  #355 (line in Coconut source)
    "encodeUtf32BE",  #356 (line in Coconut source)
    "encodeUtf8Builder",  #357 (line in Coconut source)
    "encodeUtf8BuilderEscaped",  #358 (line in Coconut source)
    "decodeASCII_",  #359 (line in Coconut source)
    "decodeASCIIPrefix",  #360 (line in Coconut source)
    "Decoding",  #361 (line in Coconut source)
    "Some",  #362 (line in Coconut source)
    "streamDecodeUtf8",  #363 (line in Coconut source)
    "streamDecodeUtf8With",  #364 (line in Coconut source)
    "validateUtf8Chunk",  #365 (line in Coconut source)
    "Utf8State",  #366 (line in Coconut source)
    "startUtf8State",  #367 (line in Coconut source)
    "validateUtf8More",  #368 (line in Coconut source)
    "decodeUtf8Chunk",  #369 (line in Coconut source)
    "decodeUtf8More",  #370 (line in Coconut source)
    "StrictBuilder",  #371 (line in Coconut source)
    "StrictTextBuilder",  #372 (line in Coconut source)
    "textToStrictBuilder",  #373 (line in Coconut source)
    "strictBuilderToText"]  #374 (line in Coconut source)
