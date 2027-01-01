#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf2bf3101

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Codec/CBOR/Encoding.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.CBOR.Encoding (the cborg package): writing CBOR a piece at a time, for
the __encode__ methods of Codec.Serialise.

    encodeListLen(2) <> encodeWord(0) <> encodeString("hi")

An Encoding is just its bytes. Unlike Codec.CBOR.Term's, floats keep the size
that they're given here, which is 64 bits for encodeDouble.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import struct as _struct  #11 (line in Coconut source)

from prelude.Codec.CBOR.Term import _head  #13 (line in Coconut source)
from prelude.Codec.CBOR.Term import encodeTerm  #13 (line in Coconut source)

if TYPE_CHECKING:  #15 (line in Coconut source)
    Encoding = _coconut.TypeAliasType("Encoding", 'bytes')  # type: _coconut.typing.TypeAlias  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    Encoding = _coconut_type_alias('Encoding', 'bytes', _coconut.globals())  #15 (line in Coconut source)



@_coconut_tco  #18 (line in Coconut source)
def encodeInteger(n: int) -> Encoding:  #18 (line in Coconut source)
    """
    encodeInteger :: Integer -> Encoding
    -- in as few bytes as it can be
    """  #22 (line in Coconut source)
    return _coconut_tail_call_of(encodeTerm)(n)  #23 (line in Coconut source)


#: encodeWord :: Word -> Encoding
#: encodeInt :: Int -> Encoding
if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeInteger)  #18 (line in Coconut source)


encodeWord = encodeInt = encodeInteger  #28 (line in Coconut source)


def encodeBytes(bs: bytes) -> Encoding:  #31 (line in Coconut source)
    """
    encodeBytes :: ByteString -> Encoding
    """  #34 (line in Coconut source)
    return _head(2, len(bs)) + bs  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeBytes)  #31 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def encodeString(s: str) -> Encoding:  #38 (line in Coconut source)
    """
    encodeString :: Text -> Encoding
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(encodeTerm)(s)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeString)  #38 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def encodeListLen(n: int) -> Encoding:  #45 (line in Coconut source)
    """
    encodeListLen :: Word -> Encoding
    -- the start of a list with so many elements, which are to follow it
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(_head)(4, n)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeListLen)  #45 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def encodeMapLen(n: int) -> Encoding:  #53 (line in Coconut source)
    """
    encodeMapLen :: Word -> Encoding
    -- the start of a map, whose keys and values take turns
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(_head)(5, n)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeMapLen)  #53 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def encodeTag(tag: int) -> Encoding:  #61 (line in Coconut source)
    """
    encodeTag :: Word -> Encoding
    -- goes before what has the tag
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(_head)(6, tag)  #66 (line in Coconut source)


#: encodeBytesIndef, encodeStringIndef, encodeListLenIndef, encodeMapLenIndef :: Encoding
#: -- the start of something that goes on until encodeBreak
if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeTag)  #61 (line in Coconut source)


encodeBytesIndef: Encoding = b"\x5f"  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)
encodeStringIndef: Encoding = b"\x7f"  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)
encodeListLenIndef: Encoding = b"\x9f"  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
encodeMapLenIndef: Encoding = b"\xbf"  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)

#: encodeBreak :: Encoding
encodeBreak: Encoding = b"\xff"  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def encodeBool(b: bool) -> Encoding:  #80 (line in Coconut source)
    """
    encodeBool :: Bool -> Encoding
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(encodeTerm)(bool(b))  #84 (line in Coconut source)


#: encodeNull, encodeUndef :: Encoding
if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeBool)  #80 (line in Coconut source)


encodeNull: Encoding = b"\xf6"  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
encodeUndef: Encoding = b"\xf7"  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def encodeSimple(n: int) -> Encoding:  #92 (line in Coconut source)
    """
    encodeSimple :: Word8 -> Encoding
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(_head)(7, n)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeSimple)  #92 (line in Coconut source)


def _float_as(head: bytes, fmt: str, nan: bytes, x: float) -> Encoding:  #99 (line in Coconut source)
    # (all NaNs are the same one, as in Haskell)
    return head + (nan if x != x else _struct.pack(fmt, x))  #101 (line in Coconut source)


#: encodeFloat16, encodeFloat, encodeDouble :: Float -> Encoding
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_as)  #99 (line in Coconut source)


encodeFloat16: _coconut.typing.Callable[[float], Encoding] = _coconut_partial(_float_as, b"\xf9", ">e", b"\x7e\x00")  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)
encodeFloat: _coconut.typing.Callable[[float], Encoding] = _coconut_partial(_float_as, b"\xfa", ">f", b"\x7f\xc0\x00\x00")  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)
encodeDouble: _coconut.typing.Callable[[float], Encoding] = _coconut_partial(_float_as, b"\xfb", ">d", b"\x7f\xf8" + bytes(6))  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)


def encodePreEncoded(bs: bytes) -> Encoding:  #110 (line in Coconut source)
    """
    encodePreEncoded :: ByteString -> Encoding
    -- something that's already in CBOR
    """  #114 (line in Coconut source)
    return bs  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePreEncoded)  #110 (line in Coconut source)


__all__ = [  #118 (line in Coconut source)
    "Encoding",  #119 (line in Coconut source)
    "encodeInteger",  #120 (line in Coconut source)
    "encodeWord",  #121 (line in Coconut source)
    "encodeInt",  #122 (line in Coconut source)
    "encodeBytes",  #123 (line in Coconut source)
    "encodeString",  #124 (line in Coconut source)
    "encodeListLen",  #125 (line in Coconut source)
    "encodeMapLen",  #126 (line in Coconut source)
    "encodeTag",  #127 (line in Coconut source)
    "encodeBytesIndef",  #128 (line in Coconut source)
    "encodeStringIndef",  #129 (line in Coconut source)
    "encodeListLenIndef",  #130 (line in Coconut source)
    "encodeMapLenIndef",  #131 (line in Coconut source)
    "encodeBreak",  #132 (line in Coconut source)
    "encodeBool",  #133 (line in Coconut source)
    "encodeNull",  #134 (line in Coconut source)
    "encodeUndef",  #135 (line in Coconut source)
    "encodeSimple",  #136 (line in Coconut source)
    "encodeFloat16",  #137 (line in Coconut source)
    "encodeFloat",  #138 (line in Coconut source)
    "encodeDouble",  #139 (line in Coconut source)
    "encodePreEncoded"]  #140 (line in Coconut source)
