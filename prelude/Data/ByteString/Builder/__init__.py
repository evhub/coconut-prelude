#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x47a4b755

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Data/ByteString/Builder/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.ByteString.Builder: putting together long ByteStrings from small
pieces, with a constant-time (<>). (On bytes, a <> b copies both a and b, so
building something up with it takes quadratic time.)

    import prelude.Data.ByteString.Builder as BB

    row = xs => intercalateMap(BB.char8(","), BB.intDec, xs)
    BB.toLazyByteString(BB.intDec(42) <> BB.charUtf8(",") <> BB.word16BE(258)) == b"42,\x01\x02"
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



import struct as _struct  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.base.builder import Rope  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.Data.ByteString import _binary  #18 (line in Coconut source)


class Builder(Rope):  #21 (line in Coconut source)
    """
    data Builder
    -- a Monoid, whose (<>) takes constant time
    """  #25 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _empty = b""  #27 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def toLazyByteString(builder: Builder) -> bytes:  #30 (line in Coconut source)
    """
    toLazyByteString :: Builder -> LazyByteString
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(builder.build)()  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLazyByteString)  #30 (line in Coconut source)


def _write(h: T.Any, builder: Builder) -> Unit:  #37 (line in Coconut source)
    return (() if (__coconut_none_coalesce_0__ := _binary(h).writelines(builder.chunks())) is None else __coconut_none_coalesce_0__)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #37 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def hPutBuilder(h: T.Any, builder: Builder) -> IO[Unit]:  #41 (line in Coconut source)
    """
    hPutBuilder :: Handle -> Builder -> IO ()
    -- writes the pieces one at a time, without joining them first
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(h, builder))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutBuilder)  #41 (line in Coconut source)


def _write_file(path: str, builder: Builder) -> Unit:  #49 (line in Coconut source)
    with open(path, "wb") as f:  #50 (line in Coconut source)
        return _write(f, builder)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #49 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def writeFile(path: str, builder: Builder) -> IO[Unit]:  #54 (line in Coconut source)
    """
    writeFile :: FilePath -> Builder -> IO ()
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_file(path, builder))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #54 (line in Coconut source)


def byteString(bs: bytes) -> Builder:  #61 (line in Coconut source)
    """
    byteString :: StrictByteString -> Builder
    """  #64 (line in Coconut source)
    return Builder(bs)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byteString)  #61 (line in Coconut source)


lazyByteString = byteString  #68 (line in Coconut source)
shortByteString = byteString  #69 (line in Coconut source)


def byteStringHex(bs: bytes) -> Builder:  #72 (line in Coconut source)
    """
    byteStringHex :: StrictByteString -> Builder
    -- two hexadecimal digits for each byte
    """  #76 (line in Coconut source)
    return Builder(bs.hex().encode("ascii"))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byteStringHex)  #72 (line in Coconut source)


lazyByteStringHex = byteStringHex  #80 (line in Coconut source)


def _fixed(size: int, order: T.Literal["big", "little"], signed: bool, n: int) -> Builder:  #83 (line in Coconut source)
    return Builder(int(n).to_bytes(size, order, signed=signed))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixed)  #83 (line in Coconut source)


def _ascii(to_str: _coconut.typing.Callable[[T.Any], str], x: T.Any) -> Builder:  #87 (line in Coconut source)
    return Builder(to_str(x).encode("ascii"))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ascii)  #87 (line in Coconut source)


def _fixed_hex(bits: int, n: int) -> Builder:  #91 (line in Coconut source)
    return Builder(f"{n & ((1 << bits) - 1):0{bits // 4}x}".encode("ascii"))  #92 (line in Coconut source)


# Fixed-width binary encodings, which raise an OverflowError for a number
#  that doesn't fit (big-endian, and then little-endian):

#: int8 :: Int8 -> Builder
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixed_hex)  #91 (line in Coconut source)


int8: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 1, "big", True)  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)

#: word8 :: Word8 -> Builder
word8: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 1, "big", False)  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)

#: int16BE :: Int16 -> Builder
int16BE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 2, "big", True)  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)

#: int32BE :: Int32 -> Builder
int32BE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 4, "big", True)  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)

#: int64BE :: Int64 -> Builder
int64BE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 8, "big", True)  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)

#: word16BE :: Word16 -> Builder
word16BE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 2, "big", False)  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)

#: word32BE :: Word32 -> Builder
word32BE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 4, "big", False)  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)

#: word64BE :: Word64 -> Builder
word64BE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 8, "big", False)  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)

#: floatBE :: Float -> Builder
#: -- an IEEE 754 single
floatBE: _coconut.typing.Callable[[float], Builder] = _coconut_base_compose(_struct.Struct(">f").pack, (Builder, 0, False))  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)

#: doubleBE :: Double -> Builder
#: -- an IEEE 754 double
doubleBE: _coconut.typing.Callable[[float], Builder] = _coconut_base_compose(_struct.Struct(">d").pack, (Builder, 0, False))  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)

#: int16LE :: Int16 -> Builder
int16LE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 2, "little", True)  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)

#: int32LE :: Int32 -> Builder
int32LE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 4, "little", True)  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)

#: int64LE :: Int64 -> Builder
int64LE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 8, "little", True)  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)

#: word16LE :: Word16 -> Builder
word16LE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 2, "little", False)  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)

#: word32LE :: Word32 -> Builder
word32LE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 4, "little", False)  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)

#: word64LE :: Word64 -> Builder
word64LE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 8, "little", False)  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)

#: floatLE :: Float -> Builder
#: -- an IEEE 754 single
floatLE: _coconut.typing.Callable[[float], Builder] = _coconut_base_compose(_struct.Struct("<f").pack, (Builder, 0, False))  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)

#: doubleLE :: Double -> Builder
#: -- an IEEE 754 double
doubleLE: _coconut.typing.Callable[[float], Builder] = _coconut_base_compose(_struct.Struct("<d").pack, (Builder, 0, False))  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)


# Characters and strings:

#: char7 :: Char -> Builder
#: -- keeps only the low 7 bits
char7: _coconut.typing.Callable[[str], Builder] = lambda c: Builder(bytes((ord(c) & 0x7f,)))  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)

#: string7 :: String -> Builder
string7: _coconut.typing.Callable[[str], Builder] = lambda s: Builder(bytes((ord(c) & 0x7f for c in s)))  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #164 (line in Coconut source)

#: char8 :: Char -> Builder
#: -- keeps only the low 8 bits
char8: _coconut.typing.Callable[[str], Builder] = lambda c: Builder(bytes((ord(c) & 0xff,)))  #168 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)

#: string8 :: String -> Builder
string8: _coconut.typing.Callable[[str], Builder] = lambda s: Builder(bytes((ord(c) & 0xff for c in s)))  #171 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #171 (line in Coconut source)

#: charUtf8 :: Char -> Builder
charUtf8: _coconut.typing.Callable[[str], Builder] = _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.encode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-8")), (Builder, 0, False))  #174 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #174 (line in Coconut source)

#: stringUtf8 :: String -> Builder
stringUtf8: _coconut.typing.Callable[[str], Builder] = _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.encode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-8")), (Builder, 0, False))  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)


# Numbers as decimal text:

#: intDec :: Int -> Builder
intDec: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_ascii, _coconut_base_compose(int, (str, 0, False)))  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)

#: integerDec :: Integer -> Builder
integerDec: _coconut.typing.Callable[[int], Builder] = intDec  #186 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #186 (line in Coconut source)

#: int8Dec :: Int8 -> Builder
int8Dec: _coconut.typing.Callable[[int], Builder] = intDec  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)

#: int16Dec :: Int16 -> Builder
int16Dec: _coconut.typing.Callable[[int], Builder] = intDec  #192 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)

#: int32Dec :: Int32 -> Builder
int32Dec: _coconut.typing.Callable[[int], Builder] = intDec  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)

#: int64Dec :: Int64 -> Builder
int64Dec: _coconut.typing.Callable[[int], Builder] = intDec  #198 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #198 (line in Coconut source)

#: wordDec :: Word -> Builder
wordDec: _coconut.typing.Callable[[int], Builder] = intDec  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)

#: word8Dec :: Word8 -> Builder
word8Dec: _coconut.typing.Callable[[int], Builder] = intDec  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)

#: word16Dec :: Word16 -> Builder
word16Dec: _coconut.typing.Callable[[int], Builder] = intDec  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)

#: word32Dec :: Word32 -> Builder
word32Dec: _coconut.typing.Callable[[int], Builder] = intDec  #210 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #210 (line in Coconut source)

#: word64Dec :: Word64 -> Builder
word64Dec: _coconut.typing.Callable[[int], Builder] = intDec  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)


# Numbers as hexadecimal text, in lowercase and big-endian: the shortest,
#  and then with every digit of the type (in two's complement if negative):

#: wordHex :: Word -> Builder
wordHex: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_ascii, "{:x}".format)  #220 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #220 (line in Coconut source)

#: word8Hex :: Word8 -> Builder
word8Hex: _coconut.typing.Callable[[int], Builder] = wordHex  #223 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #223 (line in Coconut source)

#: word16Hex :: Word16 -> Builder
word16Hex: _coconut.typing.Callable[[int], Builder] = wordHex  #226 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #226 (line in Coconut source)

#: word32Hex :: Word32 -> Builder
word32Hex: _coconut.typing.Callable[[int], Builder] = wordHex  #229 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #229 (line in Coconut source)

#: word64Hex :: Word64 -> Builder
word64Hex: _coconut.typing.Callable[[int], Builder] = wordHex  #232 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)

#: int8HexFixed :: Int8 -> Builder
int8HexFixed: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed_hex, 8)  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #235 (line in Coconut source)

#: int16HexFixed :: Int16 -> Builder
int16HexFixed: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed_hex, 16)  #238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #238 (line in Coconut source)

#: int32HexFixed :: Int32 -> Builder
int32HexFixed: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed_hex, 32)  #241 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)

#: int64HexFixed :: Int64 -> Builder
int64HexFixed: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed_hex, 64)  #244 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #244 (line in Coconut source)

#: word8HexFixed :: Word8 -> Builder
word8HexFixed: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed_hex, 8)  #247 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #247 (line in Coconut source)

#: word16HexFixed :: Word16 -> Builder
word16HexFixed: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed_hex, 16)  #250 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #250 (line in Coconut source)

#: word32HexFixed :: Word32 -> Builder
word32HexFixed: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed_hex, 32)  #253 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #253 (line in Coconut source)

#: word64HexFixed :: Word64 -> Builder
word64HexFixed: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed_hex, 64)  #256 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)

#: floatHexFixed :: Float -> Builder
floatHexFixed: _coconut.typing.Callable[[float], Builder] = _coconut_base_compose(floatBE, (((lambda _coconut_obj: _coconut_obj.build()) if TYPE_CHECKING else _coconut.operator.methodcaller("build")), 0, False), (byteStringHex, 0, False))  #259 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #259 (line in Coconut source)

#: doubleHexFixed :: Double -> Builder
doubleHexFixed: _coconut.typing.Callable[[float], Builder] = _coconut_base_compose(doubleBE, (((lambda _coconut_obj: _coconut_obj.build()) if TYPE_CHECKING else _coconut.operator.methodcaller("build")), 0, False), (byteStringHex, 0, False))  #262 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #262 (line in Coconut source)


from prelude.Data.ByteString.Builder.RealFloat import floatDec  # NOQA (re-exported; it needs Builder)  #265 (line in Coconut source)
from prelude.Data.ByteString.Builder.RealFloat import doubleDec  # NOQA (re-exported; it needs Builder)  #265 (line in Coconut source)


__all__ = [  #268 (line in Coconut source)
    "Builder",  #269 (line in Coconut source)
    "toLazyByteString",  #270 (line in Coconut source)
    "hPutBuilder",  #271 (line in Coconut source)
    "writeFile",  #272 (line in Coconut source)
    "byteString",  #273 (line in Coconut source)
    "lazyByteString",  #274 (line in Coconut source)
    "shortByteString",  #275 (line in Coconut source)
    "int8",  #276 (line in Coconut source)
    "word8",  #277 (line in Coconut source)
    "int16BE",  #278 (line in Coconut source)
    "int32BE",  #279 (line in Coconut source)
    "int64BE",  #280 (line in Coconut source)
    "word16BE",  #281 (line in Coconut source)
    "word32BE",  #282 (line in Coconut source)
    "word64BE",  #283 (line in Coconut source)
    "floatBE",  #284 (line in Coconut source)
    "doubleBE",  #285 (line in Coconut source)
    "int16LE",  #286 (line in Coconut source)
    "int32LE",  #287 (line in Coconut source)
    "int64LE",  #288 (line in Coconut source)
    "word16LE",  #289 (line in Coconut source)
    "word32LE",  #290 (line in Coconut source)
    "word64LE",  #291 (line in Coconut source)
    "floatLE",  #292 (line in Coconut source)
    "doubleLE",  #293 (line in Coconut source)
    "char7",  #294 (line in Coconut source)
    "string7",  #295 (line in Coconut source)
    "char8",  #296 (line in Coconut source)
    "string8",  #297 (line in Coconut source)
    "charUtf8",  #298 (line in Coconut source)
    "stringUtf8",  #299 (line in Coconut source)
    "intDec",  #300 (line in Coconut source)
    "integerDec",  #301 (line in Coconut source)
    "int8Dec",  #302 (line in Coconut source)
    "int16Dec",  #303 (line in Coconut source)
    "int32Dec",  #304 (line in Coconut source)
    "int64Dec",  #305 (line in Coconut source)
    "wordDec",  #306 (line in Coconut source)
    "word8Dec",  #307 (line in Coconut source)
    "word16Dec",  #308 (line in Coconut source)
    "word32Dec",  #309 (line in Coconut source)
    "word64Dec",  #310 (line in Coconut source)
    "wordHex",  #311 (line in Coconut source)
    "word8Hex",  #312 (line in Coconut source)
    "word16Hex",  #313 (line in Coconut source)
    "word32Hex",  #314 (line in Coconut source)
    "word64Hex",  #315 (line in Coconut source)
    "int8HexFixed",  #316 (line in Coconut source)
    "int16HexFixed",  #317 (line in Coconut source)
    "int32HexFixed",  #318 (line in Coconut source)
    "int64HexFixed",  #319 (line in Coconut source)
    "word8HexFixed",  #320 (line in Coconut source)
    "word16HexFixed",  #321 (line in Coconut source)
    "word32HexFixed",  #322 (line in Coconut source)
    "word64HexFixed",  #323 (line in Coconut source)
    "floatHexFixed",  #324 (line in Coconut source)
    "doubleHexFixed",  #325 (line in Coconut source)
    "byteStringHex",  #326 (line in Coconut source)
    "lazyByteStringHex",  #327 (line in Coconut source)
    "floatDec",  #328 (line in Coconut source)
    "doubleDec"]  #329 (line in Coconut source)
