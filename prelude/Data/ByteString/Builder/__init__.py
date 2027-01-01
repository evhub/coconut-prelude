#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcfcf3309

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/Data/ByteString/Builder/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.ByteString.Builder: putting together long ByteStrings from small
pieces, with a constant-time (<>). (On bytes, a <> b copies both a and b, so
building something up with it takes quadratic time.)

    import prelude.Data.ByteString.Builder as BB
    from prelude import operator <>

    row = xs => intercalateMap(BB.char8(","), BB.intDec, xs)
    BB.toLazyByteString(BB.intDec(42) <> BB.charUtf8(",") <> BB.word16BE(258)) == b"42,\\x01\\x02"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



import struct as _struct  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.builder import Rope  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.Data.ByteString import _binary  #19 (line in Coconut source)


class Builder(Rope):  #22 (line in Coconut source)
    """
    data Builder
    -- a Monoid, whose (<>) takes constant time
    """  #26 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _empty = b""  #28 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def toLazyByteString(builder: Builder) -> bytes:  #31 (line in Coconut source)
    """
    toLazyByteString :: Builder -> LazyByteString
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(builder.build)()  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLazyByteString)  #31 (line in Coconut source)


def _write(h: T.Any, builder: Builder) -> Unit:  #38 (line in Coconut source)
    return (() if (__coconut_none_coalesce_0__ := _binary(h).writelines(builder.chunks())) is None else __coconut_none_coalesce_0__)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #38 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def hPutBuilder(h: T.Any, builder: Builder) -> IO[Unit]:  #42 (line in Coconut source)
    """
    hPutBuilder :: Handle -> Builder -> IO ()
    -- writes the pieces one at a time, without joining them first
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(h, builder))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutBuilder)  #42 (line in Coconut source)


def _write_file(path: str, builder: Builder) -> Unit:  #50 (line in Coconut source)
    with open(path, "wb") as f:  #51 (line in Coconut source)
        return _write(f, builder)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #50 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def writeFile(path: str, builder: Builder) -> IO[Unit]:  #55 (line in Coconut source)
    """
    writeFile :: FilePath -> Builder -> IO ()
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_file(path, builder))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #55 (line in Coconut source)


def byteString(bs: bytes) -> Builder:  #62 (line in Coconut source)
    """
    byteString :: StrictByteString -> Builder
    """  #65 (line in Coconut source)
    return Builder(bs)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byteString)  #62 (line in Coconut source)


lazyByteString = byteString  #69 (line in Coconut source)
shortByteString = byteString  #70 (line in Coconut source)


def byteStringHex(bs: bytes) -> Builder:  #73 (line in Coconut source)
    """
    byteStringHex :: StrictByteString -> Builder
    -- two hexadecimal digits for each byte
    """  #77 (line in Coconut source)
    return Builder(bs.hex().encode("ascii"))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byteStringHex)  #73 (line in Coconut source)


lazyByteStringHex = byteStringHex  #81 (line in Coconut source)


def _fixed(  #84 (line in Coconut source)
    size: int,  #85 (line in Coconut source)
    order: T.Literal["big", "little"],  #86 (line in Coconut source)
    signed: bool,  #87 (line in Coconut source)
    n: int  #88 (line in Coconut source)
    ) -> Builder:  #89 (line in Coconut source)
    return Builder(int(n).to_bytes(size, order, signed=signed))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixed)  #84 (line in Coconut source)


def _ascii(to_str: _coconut.typing.Callable[[T.Any], str], x: T.Any) -> Builder:  #93 (line in Coconut source)
    return Builder(to_str(x).encode("ascii"))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ascii)  #93 (line in Coconut source)


def _fixed_hex(bits: int, n: int) -> Builder:  #97 (line in Coconut source)
    return Builder(f"{n & ((1 << bits) - 1):0{bits // 4}x}".encode("ascii"))  #98 (line in Coconut source)


# Fixed-width binary encodings, which raise an OverflowError for a number
#  that doesn't fit (big-endian, and then little-endian):

#: int8 :: Int8 -> Builder
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixed_hex)  #97 (line in Coconut source)


int8: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 1, "big", True)  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)

#: word8 :: Word8 -> Builder
word8: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 1, "big", False)  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)

#: int16BE :: Int16 -> Builder
int16BE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 2, "big", True)  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)

#: int32BE :: Int32 -> Builder
int32BE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 4, "big", True)  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)

#: int64BE :: Int64 -> Builder
int64BE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 8, "big", True)  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)

#: word16BE :: Word16 -> Builder
word16BE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 2, "big", False)  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)

#: word32BE :: Word32 -> Builder
word32BE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 4, "big", False)  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)

#: word64BE :: Word64 -> Builder
word64BE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 8, "big", False)  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)

#: floatBE :: Float -> Builder
#: -- an IEEE 754 single
floatBE: _coconut.typing.Callable[[float], Builder] = _coconut_base_compose(_struct.Struct(">f").pack, (Builder, 0, False))  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)

#: doubleBE :: Double -> Builder
#: -- an IEEE 754 double
doubleBE: _coconut.typing.Callable[[float], Builder] = _coconut_base_compose(_struct.Struct(">d").pack, (Builder, 0, False))  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)

#: int16LE :: Int16 -> Builder
int16LE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 2, "little", True)  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)

#: int32LE :: Int32 -> Builder
int32LE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 4, "little", True)  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)

#: int64LE :: Int64 -> Builder
int64LE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 8, "little", True)  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)

#: word16LE :: Word16 -> Builder
word16LE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 2, "little", False)  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)

#: word32LE :: Word32 -> Builder
word32LE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 4, "little", False)  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)

#: word64LE :: Word64 -> Builder
word64LE: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed, 8, "little", False)  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)

#: floatLE :: Float -> Builder
#: -- an IEEE 754 single
floatLE: _coconut.typing.Callable[[float], Builder] = _coconut_base_compose(_struct.Struct("<f").pack, (Builder, 0, False))  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)

#: doubleLE :: Double -> Builder
#: -- an IEEE 754 double
doubleLE: _coconut.typing.Callable[[float], Builder] = _coconut_base_compose(_struct.Struct("<d").pack, (Builder, 0, False))  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)


# Characters and strings:

#: char7 :: Char -> Builder
#: -- keeps only the low 7 bits
char7: _coconut.typing.Callable[[str], Builder] = lambda c: Builder(bytes((ord(c) & 0x7f,)))  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)

#: string7 :: String -> Builder
string7: _coconut.typing.Callable[[str], Builder] = lambda s: Builder(bytes((ord(c) & 0x7f for c in s)))  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)

#: char8 :: Char -> Builder
#: -- keeps only the low 8 bits
char8: _coconut.typing.Callable[[str], Builder] = lambda c: Builder(bytes((ord(c) & 0xff,)))  #174 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #174 (line in Coconut source)

#: string8 :: String -> Builder
string8: _coconut.typing.Callable[[str], Builder] = lambda s: Builder(bytes((ord(c) & 0xff for c in s)))  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)

#: charUtf8 :: Char -> Builder
charUtf8: _coconut.typing.Callable[[str], Builder] = _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.encode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-8")), (Builder, 0, False))  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)

#: stringUtf8 :: String -> Builder
stringUtf8: _coconut.typing.Callable[[str], Builder] = _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.encode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-8")), (Builder, 0, False))  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)


# Numbers as decimal text:

#: intDec :: Int -> Builder
intDec: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_ascii, _coconut_base_compose(int, (str, 0, False)))  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)

#: integerDec :: Integer -> Builder
integerDec: _coconut.typing.Callable[[int], Builder] = intDec  #192 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)

#: int8Dec :: Int8 -> Builder
int8Dec: _coconut.typing.Callable[[int], Builder] = intDec  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)

#: int16Dec :: Int16 -> Builder
int16Dec: _coconut.typing.Callable[[int], Builder] = intDec  #198 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #198 (line in Coconut source)

#: int32Dec :: Int32 -> Builder
int32Dec: _coconut.typing.Callable[[int], Builder] = intDec  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)

#: int64Dec :: Int64 -> Builder
int64Dec: _coconut.typing.Callable[[int], Builder] = intDec  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)

#: wordDec :: Word -> Builder
wordDec: _coconut.typing.Callable[[int], Builder] = intDec  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)

#: word8Dec :: Word8 -> Builder
word8Dec: _coconut.typing.Callable[[int], Builder] = intDec  #210 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #210 (line in Coconut source)

#: word16Dec :: Word16 -> Builder
word16Dec: _coconut.typing.Callable[[int], Builder] = intDec  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)

#: word32Dec :: Word32 -> Builder
word32Dec: _coconut.typing.Callable[[int], Builder] = intDec  #216 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #216 (line in Coconut source)

#: word64Dec :: Word64 -> Builder
word64Dec: _coconut.typing.Callable[[int], Builder] = intDec  #219 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #219 (line in Coconut source)


# Numbers as hexadecimal text, in lowercase and big-endian: the shortest,
#  and then with every digit of the type (in two's complement if negative):

#: wordHex :: Word -> Builder
wordHex: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_ascii, "{:x}".format)  #226 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #226 (line in Coconut source)

#: word8Hex :: Word8 -> Builder
word8Hex: _coconut.typing.Callable[[int], Builder] = wordHex  #229 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #229 (line in Coconut source)

#: word16Hex :: Word16 -> Builder
word16Hex: _coconut.typing.Callable[[int], Builder] = wordHex  #232 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)

#: word32Hex :: Word32 -> Builder
word32Hex: _coconut.typing.Callable[[int], Builder] = wordHex  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #235 (line in Coconut source)

#: word64Hex :: Word64 -> Builder
word64Hex: _coconut.typing.Callable[[int], Builder] = wordHex  #238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #238 (line in Coconut source)

#: int8HexFixed :: Int8 -> Builder
int8HexFixed: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed_hex, 8)  #241 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)

#: int16HexFixed :: Int16 -> Builder
int16HexFixed: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed_hex, 16)  #244 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #244 (line in Coconut source)

#: int32HexFixed :: Int32 -> Builder
int32HexFixed: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed_hex, 32)  #247 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #247 (line in Coconut source)

#: int64HexFixed :: Int64 -> Builder
int64HexFixed: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed_hex, 64)  #250 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #250 (line in Coconut source)

#: word8HexFixed :: Word8 -> Builder
word8HexFixed: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed_hex, 8)  #253 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #253 (line in Coconut source)

#: word16HexFixed :: Word16 -> Builder
word16HexFixed: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed_hex, 16)  #256 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)

#: word32HexFixed :: Word32 -> Builder
word32HexFixed: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed_hex, 32)  #259 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #259 (line in Coconut source)

#: word64HexFixed :: Word64 -> Builder
word64HexFixed: _coconut.typing.Callable[[int], Builder] = _coconut_partial(_fixed_hex, 64)  #262 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #262 (line in Coconut source)

#: floatHexFixed :: Float -> Builder
floatHexFixed: _coconut.typing.Callable[[float], Builder] = _coconut_base_compose(floatBE, (((lambda _coconut_obj: _coconut_obj.build()) if TYPE_CHECKING else _coconut.operator.methodcaller("build")), 0, False), (byteStringHex, 0, False))  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)

#: doubleHexFixed :: Double -> Builder
doubleHexFixed: _coconut.typing.Callable[[float], Builder] = _coconut_base_compose(doubleBE, (((lambda _coconut_obj: _coconut_obj.build()) if TYPE_CHECKING else _coconut.operator.methodcaller("build")), 0, False), (byteStringHex, 0, False))  #268 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #268 (line in Coconut source)


from prelude.Data.ByteString.Builder.RealFloat import floatDec  # NOQA (re-exported; it needs Builder)  #271 (line in Coconut source)
from prelude.Data.ByteString.Builder.RealFloat import doubleDec  # NOQA (re-exported; it needs Builder)  #271 (line in Coconut source)


__all__ = [  #274 (line in Coconut source)
    "Builder",  #275 (line in Coconut source)
    "toLazyByteString",  #276 (line in Coconut source)
    "hPutBuilder",  #277 (line in Coconut source)
    "writeFile",  #278 (line in Coconut source)
    "byteString",  #279 (line in Coconut source)
    "lazyByteString",  #280 (line in Coconut source)
    "shortByteString",  #281 (line in Coconut source)
    "int8",  #282 (line in Coconut source)
    "word8",  #283 (line in Coconut source)
    "int16BE",  #284 (line in Coconut source)
    "int32BE",  #285 (line in Coconut source)
    "int64BE",  #286 (line in Coconut source)
    "word16BE",  #287 (line in Coconut source)
    "word32BE",  #288 (line in Coconut source)
    "word64BE",  #289 (line in Coconut source)
    "floatBE",  #290 (line in Coconut source)
    "doubleBE",  #291 (line in Coconut source)
    "int16LE",  #292 (line in Coconut source)
    "int32LE",  #293 (line in Coconut source)
    "int64LE",  #294 (line in Coconut source)
    "word16LE",  #295 (line in Coconut source)
    "word32LE",  #296 (line in Coconut source)
    "word64LE",  #297 (line in Coconut source)
    "floatLE",  #298 (line in Coconut source)
    "doubleLE",  #299 (line in Coconut source)
    "char7",  #300 (line in Coconut source)
    "string7",  #301 (line in Coconut source)
    "char8",  #302 (line in Coconut source)
    "string8",  #303 (line in Coconut source)
    "charUtf8",  #304 (line in Coconut source)
    "stringUtf8",  #305 (line in Coconut source)
    "intDec",  #306 (line in Coconut source)
    "integerDec",  #307 (line in Coconut source)
    "int8Dec",  #308 (line in Coconut source)
    "int16Dec",  #309 (line in Coconut source)
    "int32Dec",  #310 (line in Coconut source)
    "int64Dec",  #311 (line in Coconut source)
    "wordDec",  #312 (line in Coconut source)
    "word8Dec",  #313 (line in Coconut source)
    "word16Dec",  #314 (line in Coconut source)
    "word32Dec",  #315 (line in Coconut source)
    "word64Dec",  #316 (line in Coconut source)
    "wordHex",  #317 (line in Coconut source)
    "word8Hex",  #318 (line in Coconut source)
    "word16Hex",  #319 (line in Coconut source)
    "word32Hex",  #320 (line in Coconut source)
    "word64Hex",  #321 (line in Coconut source)
    "int8HexFixed",  #322 (line in Coconut source)
    "int16HexFixed",  #323 (line in Coconut source)
    "int32HexFixed",  #324 (line in Coconut source)
    "int64HexFixed",  #325 (line in Coconut source)
    "word8HexFixed",  #326 (line in Coconut source)
    "word16HexFixed",  #327 (line in Coconut source)
    "word32HexFixed",  #328 (line in Coconut source)
    "word64HexFixed",  #329 (line in Coconut source)
    "floatHexFixed",  #330 (line in Coconut source)
    "doubleHexFixed",  #331 (line in Coconut source)
    "byteStringHex",  #332 (line in Coconut source)
    "lazyByteStringHex",  #333 (line in Coconut source)
    "floatDec",  #334 (line in Coconut source)
    "doubleDec"]  #335 (line in Coconut source)
