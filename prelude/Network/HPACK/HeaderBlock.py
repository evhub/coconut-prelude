#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x26a69d43

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Network/HPACK/HeaderBlock.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HPACK.HeaderBlock: header fields to bytes, and bytes to header fields.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.Control.Exception import throwIO  #10 (line in Coconut source)
from prelude.Control.Monad import when  #11 (line in Coconut source)
from prelude.Data.IORef import readIORef  #12 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #12 (line in Coconut source)
from prelude.Network.HPACK.Huffman import decodeHuffman  #13 (line in Coconut source)
from prelude.Network.HPACK.Huffman import encodeHuffman  #13 (line in Coconut source)
from prelude.Network.HPACK.Huffman import huffmanSize  #13 (line in Coconut source)
from prelude.Network.HPACK.Table import DynamicTable  #14 (line in Coconut source)
from prelude.Network.HPACK.Table import Entry  #14 (line in Coconut source)
from prelude.Network.HPACK.Table import Table  #14 (line in Coconut source)
from prelude.Network.HPACK.Table import allowedSize  #14 (line in Coconut source)
from prelude.Network.HPACK.Table import entryAt  #14 (line in Coconut source)
from prelude.Network.HPACK.Table import getHeaderListSizeLimit  #14 (line in Coconut source)
from prelude.Network.HPACK.Table import inserted  #14 (line in Coconut source)
from prelude.Network.HPACK.Table import resized  #14 (line in Coconut source)
from prelude.Network.HPACK.Table import staticField  #14 (line in Coconut source)
from prelude.Network.HPACK.Table import staticName  #14 (line in Coconut source)
from prelude.Network.HPACK.Table import staticTableSize  #14 (line in Coconut source)
from prelude.Network.HPACK.Table import takeSizeUpdates  #14 (line in Coconut source)
from prelude.Network.HPACK.Types import EncodeStrategy  #28 (line in Coconut source)
from prelude.Network.HPACK.Types import HeaderBlockTruncated  #28 (line in Coconut source)
from prelude.Network.HPACK.Types import IllegalHeaderName  #28 (line in Coconut source)
from prelude.Network.HPACK.Types import IllegalTableSizeUpdate  #28 (line in Coconut source)
from prelude.Network.HPACK.Types import Linear  #28 (line in Coconut source)
from prelude.Network.HPACK.Types import Naive  #28 (line in Coconut source)
from prelude.Network.HPACK.Types import Size  #28 (line in Coconut source)
from prelude.Network.HPACK.Types import Static  #28 (line in Coconut source)
from prelude.Network.HPACK.Types import TooLargeHeader  #28 (line in Coconut source)
from prelude.Network.HPACK.Types import TooLargeInteger  #28 (line in Coconut source)
from prelude.Network.HPACK.Types import TooLargeTableSize  #28 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import TokenHeader  #41 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import TokenHeaderList  #41 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import TokenHeaderTable  #41 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import tokenHeaderTable  #41 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import Token  #44 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import isMaxTokenIx  #44 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import isStaticToken  #44 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import toToken  #44 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenCookie  #44 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenFoldedKey  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #47 (line in Coconut source)


class BufferOverrun(Exception):  #50 (line in Coconut source)
    """
    data BufferOverrun = BufferOverrun
    -- an exception: there's no room for all of it
    """  #54 (line in Coconut source)


# Integers:

#: integerLimit :: Int
#: -- the largest that can be read
integerLimit: int = 2**30 - 1  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


def _integer(flags: int, n: int, i: int) -> bytes:  #64 (line in Coconut source)
    """A number after some flags, whose first byte has n bits for it."""  #65 (line in Coconut source)
    _coconut_where_most_0 = (1 << n) - 1  #67 (line in Coconut source)


    return bytes([flags | i,]) if i < _coconut_where_most_0 else bytes([flags | _coconut_where_most_0, *_rest_of(i - _coconut_where_most_0)])  #66 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integer)  #64 (line in Coconut source)


def _rest_of(i: int) -> bytes:  #70 (line in Coconut source)
    return bytes(  #70 (line in Coconut source)
        [*map((_coconut_complex_partial(_coconut.operator.or_, {1: 128}, 2, ())), unfold(lambda x: (x & 127, x >> 7) if x > 127 else None, i)), _last_of(i)])  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rest_of)  #70 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _last_of(i: int) -> int:  #75 (line in Coconut source)
    while True:  #75 (line in Coconut source)
        if i < 128:  #75 (line in Coconut source)
            return i  #75 (line in Coconut source)
        try:  #75 (line in Coconut source)
            _coconut_tre_check_0 = _last_of is _coconut_recursive_func_0  #75 (line in Coconut source)
        except _coconut.NameError:  #75 (line in Coconut source)
            _coconut_tre_check_0 = False  #75 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #75 (line in Coconut source)
            (i,) = (i >> 7,)  #75 (line in Coconut source)
            continue  #75 (line in Coconut source)
        else:  #75 (line in Coconut source)
            return _coconut_tail_call_of(_last_of)(i >> 7)  #75 (line in Coconut source)
        return None  #75 (line in Coconut source)


_coconut_recursive_func_0 = _last_of  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last_of)  #75 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def encodeInteger(n: int, i: int) -> bytes:  #78 (line in Coconut source)
    """
    encodeInteger :: Int -> Int -> ByteString
    -- with n bits of its first byte
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(_integer)(0, n, i)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeInteger)  #78 (line in Coconut source)


def decodeInteger(n: int, first: int, rest: bytes) -> int:  #86 (line in Coconut source)
    """
    decodeInteger :: Int -> Word8 -> ByteString -> Int
    -- raises a DecodeError, if it's larger than integerLimit or ends too early
    """  #90 (line in Coconut source)
    return _read_integer(n, first, rest, 0)[0]  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeInteger)  #86 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _read_integer(n: int, first: int, data: bytes, at: int) -> (_coconut.typing.Tuple[int, int]):  #94 (line in Coconut source)
    """A number, and where what's after it starts."""  #95 (line in Coconut source)
    _coconut_where_most_1 = (1 << n) - 1  #97 (line in Coconut source)


    if first & _coconut_where_most_1 == _coconut_where_most_1:  #96 (line in Coconut source)
        return _coconut_tail_call_of(_read_more)(data, at, 0, _coconut_where_most_1)  #96 (line in Coconut source)
    return (first & _coconut_where_most_1, at)  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_integer)  #94 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def _read_more(data: bytes, at: int, shift: int, so_far: int) -> (_coconut.typing.Tuple[int, int]):  #100 (line in Coconut source)
    while True:  #100 (line in Coconut source)
        if at >= len(data):  #101 (line in Coconut source)
            raise HeaderBlockTruncated()  #102 (line in Coconut source)
        byte = data[at]  #103 (line in Coconut source)
        total = so_far + ((byte & 127) << shift)  #104 (line in Coconut source)
        if total > integerLimit or shift > 28:  #105 (line in Coconut source)
            raise TooLargeInteger()  #106 (line in Coconut source)
        if byte & 128:  #107 (line in Coconut source)
            try:  #107 (line in Coconut source)
                _coconut_tre_check_0 = _read_more is _coconut_recursive_func_1  #107 (line in Coconut source)
            except _coconut.NameError:  #107 (line in Coconut source)
                _coconut_tre_check_0 = False  #107 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #107 (line in Coconut source)
                (data, at, shift, so_far,) = (data, at + 1, shift + 7, total,)  #107 (line in Coconut source)
                continue  #107 (line in Coconut source)
            else:  #107 (line in Coconut source)
                return _coconut_tail_call_of(_read_more)(data, at + 1, shift + 7, total)  #107 (line in Coconut source)
        return (total, at + 1)  #107 (line in Coconut source)
        return None  #100 (line in Coconut source)





_coconut_recursive_func_1 = _read_more  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_more)  #100 (line in Coconut source)


# Encoding:
def encodeString(huffman: bool, data: bytes) -> bytes:  #113 (line in Coconut source)
    """
    encodeString :: Bool -> ByteString -> ByteString
    -- by Huffman's code if it isn't longer that way
    """  #117 (line in Coconut source)
    return (  #118 (line in Coconut source)
        _integer(128, 7, huffmanSize(data)) + encodeHuffman(data)  #119 (line in Coconut source)
        if huffman and huffmanSize(data) <= len(data)  #120 (line in Coconut source)
        else _integer(0, 7, len(data)) + data)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeString)  #113 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _encoded(strategy: EncodeStrategy, table: Table, field: TokenHeader) -> (_coconut.typing.Tuple[bytes, Table]):  #125 (line in Coconut source)
        """A field, and the table after it."""  #125 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #125 (line in Coconut source)
            if _coconut.isinstance(strategy, _coconut.unhandled_data_type(EncodeStrategy, 2)[0] or EncodeStrategy):  #125 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(EncodeStrategy)(strategy))[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Naive, 0)[0] or Naive) and (_coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Static, 0)[0] or Static) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Linear, 0)[0] or Linear)) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Static, 0)[0] or Static) and _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Linear, 0)[0] or Linear):  #125 (line in Coconut source)
                    pass  #125 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Naive, 0)[0] or Naive):  #125 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #125 (line in Coconut source)
                    if _coconut.isinstance(field, _coconut.tuple) and _coconut.len(field) == 2:  #125 (line in Coconut source)
                        pass  #125 (line in Coconut source)
                    else:  #125 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(field, field if not _coconut.isinstance(field, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #125 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Static, 0)[0] or Static):  #125 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #125 (line in Coconut source)
                    if _coconut.isinstance(field, _coconut.tuple) and _coconut.len(field) == 2:  #125 (line in Coconut source)
                        pass  #125 (line in Coconut source)
                    else:  #125 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(field, field if not _coconut.isinstance(field, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #125 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Linear, 0)[0] or Linear):  #125 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #125 (line in Coconut source)
                    if _coconut.isinstance(field, _coconut.tuple) and _coconut.len(field) == 2:  #125 (line in Coconut source)
                        pass  #125 (line in Coconut source)
                    else:  #125 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(field, field if not _coconut.isinstance(field, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #125 (line in Coconut source)
            else:  #125 (line in Coconut source)
                _coconut.match_must_be_total(strategy)  #125 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, EncodeStrategy, 'EncodeStrategy', 2)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Naive, 'Naive', 0)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, EncodeStrategy, 'EncodeStrategy', 2)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Static, 'Static', 0)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, EncodeStrategy, 'EncodeStrategy', 2)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Linear, 'Linear', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Naive, _coconut.typing.cast(Naive, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #129 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((field,)))  #129 (line in Coconut source)
        _coconut_case_item_0 = field  #129 (line in Coconut source)
        if _coconut.isinstance(strategy, EncodeStrategy) and _coconut.bool():  #129 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(EncodeStrategy)(strategy))[0]  #129 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_0)  #129 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #129 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #129 (line in Coconut source)
            _coconut_case_huffman_0 = _coconut.data_fields_tuple(_coconut.fields_of(EncodeStrategy)(strategy))[1]  #129 (line in Coconut source)
            _coconut_case_token_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
            _coconut_case_value_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
            return ((_new_name(0, _coconut_case_huffman_0, tokenFoldedKey(_coconut_case_token_0), _coconut_case_value_0), table))  #130 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(Static, _coconut.typing.cast(Static, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #133 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((field,)))  #133 (line in Coconut source)
        _coconut_case_item_2 = field  #133 (line in Coconut source)
        if _coconut.isinstance(strategy, EncodeStrategy) and _coconut.bool():  #133 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(EncodeStrategy)(strategy))[0]  #133 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_1)  #133 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #133 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #133 (line in Coconut source)
            _coconut_case_huffman_1 = _coconut.data_fields_tuple(_coconut.fields_of(EncodeStrategy)(strategy))[1]  #133 (line in Coconut source)
            _coconut_case_token_1 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #133 (line in Coconut source)
            _coconut_case_value_1 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #133 (line in Coconut source)
            return ((_by_static(_coconut_case_huffman_1, tokenFoldedKey(_coconut_case_token_1), _coconut_case_value_1), table))  #134 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(Linear, _coconut.typing.cast(Linear, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #137 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((field,)))  #137 (line in Coconut source)
        _coconut_case_item_4 = field  #137 (line in Coconut source)
        if _coconut.isinstance(strategy, EncodeStrategy) and _coconut.bool():  #137 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(EncodeStrategy)(strategy))[0]  #137 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_2)  #137 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #137 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #137 (line in Coconut source)
            _coconut_case_huffman_2 = _coconut.data_fields_tuple(_coconut.fields_of(EncodeStrategy)(strategy))[1]  #137 (line in Coconut source)
            _coconut_case_token_2 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #137 (line in Coconut source)
            _coconut_case_value_2 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #137 (line in Coconut source)
            return (_by_tables(_coconut_case_huffman_2, table, _coconut_case_token_2, tokenFoldedKey(_coconut_case_token_2), _coconut_case_value_2))  #138 (line in Coconut source)


        raise _coconut.NotImplementedError  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('3 strategy, table, field', {"strategy": 'EncodeStrategy', "table": 'Table', "field": 'TokenHeader', "return": '(_coconut.typing.Tuple[bytes, Table])'})  #125 (line in Coconut source)
    def _encoded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """A field, and the table after it."""  #125 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not TYPE_CHECKING:  #125 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #125 (line in Coconut source)
        if not _coconut_match_check_0:  #129 (line in Coconut source)
            if not TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], EncodeStrategy if TYPE_CHECKING or _coconut_type(EncodeStrategy) is _coconut_type else _coconut_checkable(EncodeStrategy))) if _coconut_match_args_len == 3 else False  #129 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[2]) if (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)) else -1) if _coconut_case_fact_0 else -1  #129 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #129 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("table" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #129 (line in Coconut source)
                    _coconut_match_set_name_table = _coconut_match_args[1]  #129 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2]  #129 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, EncodeStrategy if TYPE_CHECKING or _coconut_type(EncodeStrategy) is _coconut_type else _coconut_checkable(EncodeStrategy)))) and ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #129 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, EncodeStrategy, 'EncodeStrategy', 2)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_2[0]  #129 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_2[1]  #129 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #129 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_0[0]  #129 (line in Coconut source)
                            _coconut_match_set_name_huffman = _coconut_match_temp_0[1]  #129 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_3, Naive if TYPE_CHECKING or _coconut_type(Naive) is _coconut_type else _coconut_checkable(Naive)):  #129 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Naive, 'Naive', 0)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                                if _coconut_match_temp_4 is not None:  #129 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                        _coconut_match_check_0 = True  #129 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #129 (line in Coconut source)
                                    _coconut_match_check_0 = None  #129 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_3, Naive, 'Naive', 0, ())  #129 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #129 (line in Coconut source)
                            _coconut_match_check_0 = None  #129 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, EncodeStrategy, 'EncodeStrategy', 2, ())  #129 (line in Coconut source)
                if _coconut_match_check_0:  #129 (line in Coconut source)
                    huffman = _coconut_match_set_name_huffman  #129 (line in Coconut source)
                    table = _coconut_match_set_name_table  #129 (line in Coconut source)
                    token = _coconut_match_set_name_token  #129 (line in Coconut source)
                    value = _coconut_match_set_name_value  #129 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #129 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(EncodeStrategy(Naive(), huffman), table, (token, value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)

                    return ((_new_name(0, huffman, tokenFoldedKey(token), value), table))  #130 (line in Coconut source)


        if not _coconut_match_check_0:  #133 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #133 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("table" not in _coconut_match_kwargs):  #133 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #133 (line in Coconut source)
                    _coconut_match_set_name_table = _coconut_match_args[1]  #133 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #133 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, EncodeStrategy if TYPE_CHECKING or _coconut_type(EncodeStrategy) is _coconut_type else _coconut_checkable(EncodeStrategy)))) and ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2):  #133 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, EncodeStrategy, 'EncodeStrategy', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_5 else _coconut_match_temp_5  # type: _coconut_matched_fields  #133 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_6[0]  #133 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_6[1]  #133 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #133 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[0]  #133 (line in Coconut source)
                            _coconut_match_set_name_huffman = _coconut_match_temp_7[1]  #133 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_8, Static if TYPE_CHECKING or _coconut_type(Static) is _coconut_type else _coconut_checkable(Static)):  #133 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Static, 'Static', 0)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                                if _coconut_match_temp_9 is not None:  #133 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                        _coconut_match_check_0 = True  #133 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #133 (line in Coconut source)
                                    _coconut_match_check_0 = None  #133 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_8, Static, 'Static', 0, ())  #133 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #133 (line in Coconut source)
                            _coconut_match_check_0 = None  #133 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_5, EncodeStrategy, 'EncodeStrategy', 2, ())  #133 (line in Coconut source)
                if _coconut_match_check_0:  #133 (line in Coconut source)
                    huffman = _coconut_match_set_name_huffman  #133 (line in Coconut source)
                    table = _coconut_match_set_name_table  #133 (line in Coconut source)
                    token = _coconut_match_set_name_token  #133 (line in Coconut source)
                    value = _coconut_match_set_name_value  #133 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #133 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(EncodeStrategy(Static(), huffman), table, (token, value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #133 (line in Coconut source)

                    return ((_by_static(huffman, tokenFoldedKey(token), value), table))  #134 (line in Coconut source)


        if not _coconut_match_check_0:  #137 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #137 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("table" not in _coconut_match_kwargs):  #137 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #137 (line in Coconut source)
                    _coconut_match_set_name_table = _coconut_match_args[1]  #137 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2]  #137 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, EncodeStrategy if TYPE_CHECKING or _coconut_type(EncodeStrategy) is _coconut_type else _coconut_checkable(EncodeStrategy)))) and ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2):  #137 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, EncodeStrategy, 'EncodeStrategy', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_10 else _coconut_match_temp_10  # type: _coconut_matched_fields  #137 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_11[0]  #137 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_11[1]  #137 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #137 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_12[0]  #137 (line in Coconut source)
                            _coconut_match_set_name_huffman = _coconut_match_temp_12[1]  #137 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_13, Linear if TYPE_CHECKING or _coconut_type(Linear) is _coconut_type else _coconut_checkable(Linear)):  #137 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Linear, 'Linear', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                                if _coconut_match_temp_14 is not None:  #137 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #137 (line in Coconut source)
                                        _coconut_match_check_0 = True  #137 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #137 (line in Coconut source)
                                    _coconut_match_check_0 = None  #137 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_13, Linear, 'Linear', 0, ())  #137 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #137 (line in Coconut source)
                            _coconut_match_check_0 = None  #137 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_10, EncodeStrategy, 'EncodeStrategy', 2, ())  #137 (line in Coconut source)
                if _coconut_match_check_0:  #137 (line in Coconut source)
                    huffman = _coconut_match_set_name_huffman  #137 (line in Coconut source)
                    table = _coconut_match_set_name_table  #137 (line in Coconut source)
                    token = _coconut_match_set_name_token  #137 (line in Coconut source)
                    value = _coconut_match_set_name_value  #137 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #137 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(EncodeStrategy(Linear(), huffman), table, (token, value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #137 (line in Coconut source)

                    return _coconut_tail_call_of(_by_tables)(huffman, table, token, tokenFoldedKey(token), value)  #138 (line in Coconut source)



        if not _coconut_match_check_0:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _encoded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #125 (line in Coconut source)




def _new_name(flags: int, huffman: bool, name: bytes, value: bytes) -> bytes:  #142 (line in Coconut source)
    return bytes([flags,]) + encodeString(huffman, name) + encodeString(huffman, value)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_name)  #142 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _by_static(huffman: bool, name: bytes, value: bytes) -> bytes:  #146 (line in Coconut source)
    """Without adding it to the dynamic table."""  #147 (line in Coconut source)
    whole = staticField(name, value)  #148 (line in Coconut source)
    if whole is not None:  #149 (line in Coconut source)
        return _coconut_tail_call_of(_integer)(128, 7, whole)  #150 (line in Coconut source)
    named = staticName(name)  #151 (line in Coconut source)
    if named is not None:  #152 (line in Coconut source)
        return _integer(0, 4, named) + encodeString(huffman, value)  #153 (line in Coconut source)
    return _coconut_tail_call_of(_new_name)(0, huffman, name, value)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_static)  #146 (line in Coconut source)


def _by_tables(  #157 (line in Coconut source)
    huffman: bool,  #158 (line in Coconut source)
    table: Table,  #159 (line in Coconut source)
    token: Token,  #160 (line in Coconut source)
    name: bytes,  #161 (line in Coconut source)
    value: bytes) -> (  #162 (line in Coconut source)
    _coconut.typing.Tuple[bytes, Table]):  #163 (line in Coconut source)
    if not token.shouldBeIndexed and isStaticToken(token):  #164 (line in Coconut source)
        return (_by_static(huffman, name, value), table)  #165 (line in Coconut source)
    entry = (name, value, token)  #166 (line in Coconut source)
    if entry in table.entries:  #167 (line in Coconut source)
        return (  #168 (line in Coconut source)
            _integer(128, 7, staticTableSize + 1 + table.entries.index(entry)),  #169 (line in Coconut source)
            table)  #170 (line in Coconut source)
    whole = staticField(name, value)  #172 (line in Coconut source)
    if whole is not None:  #173 (line in Coconut source)
        return (_integer(128, 7, whole), table)  #174 (line in Coconut source)
    named = staticName(name)  #175 (line in Coconut source)
    return (  #176 (line in Coconut source)
        _new_name(64, huffman, name, value)  #177 (line in Coconut source)
        if named is None  #178 (line in Coconut source)
        else _integer(64, 6, named) + encodeString(huffman, value),  #179 (line in Coconut source)
        inserted(entry, table))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_tables)  #157 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def encodeHeader(  #184 (line in Coconut source)
    strategy: EncodeStrategy,  #185 (line in Coconut source)
    size: Size,  #186 (line in Coconut source)
    table: DynamicTable,  #187 (line in Coconut source)
    headers: _coconut.typing.Sequence[Header]  #188 (line in Coconut source)
    ) -> IO[bytes]:  #189 (line in Coconut source)
    """
    encodeHeader :: EncodeStrategy -> Size -> DynamicTable -> [Header] -> IO ByteString
    -- raises a BufferOverrun if it's longer than the size
    """  #193 (line in Coconut source)
    _coconut_where_fields_0: TokenHeaderList = [  #195 (line in Coconut source)
        (toToken(name.foldedCase), value) for name, value in headers]  #196 (line in Coconut source)


    return _coconut_tail_call_of(encodeTokenHeader(size, strategy, True, table, _coconut_where_fields_0).__bind__)(_all_of)  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeHeader)  #184 (line in Coconut source)


if TYPE_CHECKING:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def _all_of(encoded: (_coconut.typing.Tuple[bytes, TokenHeaderList])) -> IO[bytes]:  #200 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((encoded,)))  #202 (line in Coconut source)
        _coconut_case_item_6 = encoded  #202 (line in Coconut source)
        if _coconut.bool():  #202 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #202 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #202 (line in Coconut source)
            data = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #202 (line in Coconut source)
            rest = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #202 (line in Coconut source)
            if not rest:  #202 (line in Coconut source)
                return IO.__pure__(data)  #202 (line in Coconut source)
        return throwIO(BufferOverrun())  #203 (line in Coconut source)


else:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('1 encoded', {"encoded": '(_coconut.typing.Tuple[bytes, TokenHeaderList])', "return": 'IO[bytes]'})  #200 (line in Coconut source)
    def _all_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        if not _coconut_match_check_1:  #202 (line in Coconut source)
            if _coconut_match_args_len == 1:  #202 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #202 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2):  #202 (line in Coconut source)
                    _coconut_match_set_name_data = _coconut_match_temp_15[0]  #202 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_15[1]  #202 (line in Coconut source)
                    if not _coconut_match_kwargs:  #202 (line in Coconut source)
                        _coconut_match_check_1 = True  #202 (line in Coconut source)
            if _coconut_match_check_1:  #202 (line in Coconut source)
                data = _coconut_match_set_name_data  #202 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #202 (line in Coconut source)
                if not rest:  #202 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #202 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((data, rest) if not rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #202 (line in Coconut source)

                    return _coconut_tail_call_of(IO.__pure__)(data)  #202 (line in Coconut source)
                else:  #202 (line in Coconut source)
                    _coconut_match_check_1 = False  #202 (line in Coconut source)

        if not _coconut_match_check_1:  #203 (line in Coconut source)
            if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_1 = True  #203 (line in Coconut source)
            if _coconut_match_check_1:  #203 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(BufferOverrun())  #203 (line in Coconut source)



        if _coconut_match_check_1 is False:  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _all_of', _coconut_match_args, _coconut_match_kwargs)  #200 (line in Coconut source)




@do  #206 (line in Coconut source)
@_coconut_lazy_annotated  #207 (line in Coconut source)
async def encodeTokenHeader(  #207 (line in Coconut source)
    size: Size,  #208 (line in Coconut source)
    strategy: EncodeStrategy,  #209 (line in Coconut source)
    first: bool,  #210 (line in Coconut source)
    table: DynamicTable,  #211 (line in Coconut source)
    fields: TokenHeaderList  #212 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[bytes, TokenHeaderList])]:  #213 (line in Coconut source)
    """
    encodeTokenHeader
        :: Size -> EncodeStrategy -> Bool -> DynamicTable -> TokenHeaderList
        -> IO (ByteString, TokenHeaderList)
    -- as many as fit into the size, and the others; first says that no others
    --  of the same block came before them
    """  #220 (line in Coconut source)
    updates = await (takeSizeUpdates(table) if first else IO.__pure__([]))  #221 (line in Coconut source)
    before = await readIORef(table.contents)  #222 (line in Coconut source)
    start = b"".join([_integer(32, 5, limit) for limit in updates])  #223 (line in Coconut source)
    data, after, rest = _encode_all(  #224 (line in Coconut source)
        strategy,  #225 (line in Coconut source)
        size - len(start),  #226 (line in Coconut source)
        [start,],  #227 (line in Coconut source)
        reduce(flip(resized), updates, before),  #228 (line in Coconut source)
        fields,  #229 (line in Coconut source)
        0)  #230 (line in Coconut source)
    await writeIORef(table.contents, after)  #232 (line in Coconut source)
    return IO.__pure__((data, rest))  #233 (line in Coconut source)



@_coconut_tco  #236 (line in Coconut source)
def _encode_all(  #236 (line in Coconut source)
    strategy: EncodeStrategy,  #237 (line in Coconut source)
    room: int,  #238 (line in Coconut source)
    so_far: T.List[bytes],  #239 (line in Coconut source)
    table: Table,  #240 (line in Coconut source)
    fields: TokenHeaderList,  #241 (line in Coconut source)
    at: int) -> (  #242 (line in Coconut source)
    _coconut.typing.Tuple[bytes, Table, TokenHeaderList]):  #243 (line in Coconut source)
    while True:  #236 (line in Coconut source)
        if at == len(fields):  #244 (line in Coconut source)
            return (b"".join(so_far), table, [])  #245 (line in Coconut source)
        data, after = _encoded(strategy, table, fields[at])  #246 (line in Coconut source)
        if len(data) > room:  #247 (line in Coconut source)
            return (b"".join(so_far), table, fields[at:])  #248 (line in Coconut source)
        so_far.append(data)  # NOQA (only encodeTokenHeader has this list)  #249 (line in Coconut source)
        try:  #250 (line in Coconut source)
            _coconut_tre_check_0 = _encode_all is _coconut_recursive_func_2  #250 (line in Coconut source)
        except _coconut.NameError:  #250 (line in Coconut source)
            _coconut_tre_check_0 = False  #250 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #250 (line in Coconut source)
            (strategy, room, so_far, table, fields, at,) = (strategy, room - len(data), so_far, after, fields, at + 1,)  #250 (line in Coconut source)
            continue  #250 (line in Coconut source)
        else:  #250 (line in Coconut source)
            return _coconut_tail_call_of(_encode_all)(strategy, room - len(data), so_far, after, fields, at + 1)  #250 (line in Coconut source)
        return None  #236 (line in Coconut source)





_coconut_recursive_func_2 = _encode_all  #236 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_all)  #236 (line in Coconut source)


# Decoding:
def _read_string(data: bytes, at: int) -> (_coconut.typing.Tuple[bytes, int]):  #256 (line in Coconut source)
    if at >= len(data):  #257 (line in Coconut source)
        raise HeaderBlockTruncated()  #258 (line in Coconut source)
    size, start = _read_integer(7, data[at], data, at + 1)  #259 (line in Coconut source)
    end = start + size  #260 (line in Coconut source)
    if end > len(data):  #261 (line in Coconut source)
        raise HeaderBlockTruncated()  #262 (line in Coconut source)
    found = data[start:end]  #263 (line in Coconut source)
    return (decodeHuffman(found) if data[at] & 128 else found, end)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_string)  #256 (line in Coconut source)


def _read_literal(table: Table, n: int, data: bytes, at: int) -> (_coconut.typing.Tuple[Entry, int]):  #267 (line in Coconut source)
    """A field whose value is written out, and whose name is a number of n bits, or is too."""  #268 (line in Coconut source)
    if data[at] & ((1 << n) - 1):  #269 (line in Coconut source)
        index, after = _read_integer(n, data[at], data, at + 1)  #270 (line in Coconut source)
        name, _, token = entryAt(table, index)  #271 (line in Coconut source)
        value, end = _read_string(data, after)  #272 (line in Coconut source)
        return ((name, value, token), end)  #273 (line in Coconut source)
    new_name, after_name = _read_string(data, at + 1)  #274 (line in Coconut source)
    new_value, new_end = _read_string(data, after_name)  #275 (line in Coconut source)
    return ((new_name, new_value, toToken(new_name)), new_end)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_literal)  #267 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def _read_fields(  #279 (line in Coconut source)
    table: Table,  #280 (line in Coconut source)
    so_far: T.List[TokenHeader],  #281 (line in Coconut source)
    data: bytes,  #282 (line in Coconut source)
    at: int) -> (  #283 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Sequence[TokenHeader], Table]):  #284 (line in Coconut source)
    """All of the fields from a place on."""  #285 (line in Coconut source)
    while True:  #279 (line in Coconut source)
        if at >= len(data):  #286 (line in Coconut source)
            return (so_far, table)  #287 (line in Coconut source)
        first = data[at]  #288 (line in Coconut source)
        if first & 128:  #289 (line in Coconut source)
            index, after = _read_integer(7, first, data, at + 1)  #290 (line in Coconut source)
            _, known, token = entryAt(table, index)  #291 (line in Coconut source)
            so_far.append((token, known))  # NOQA (only decoded has this list)  #292 (line in Coconut source)
            try:  #293 (line in Coconut source)
                _coconut_tre_check_0 = _read_fields is _coconut_recursive_func_3  #293 (line in Coconut source)
            except _coconut.NameError:  #293 (line in Coconut source)
                _coconut_tre_check_0 = False  #293 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #293 (line in Coconut source)
                (table, so_far, data, at,) = (table, so_far, data, after,)  #293 (line in Coconut source)
                continue  #293 (line in Coconut source)
            else:  #293 (line in Coconut source)
                return _coconut_tail_call_of(_read_fields)(table, so_far, data, after)  #293 (line in Coconut source)

        if first & 224 == 32:  #294 (line in Coconut source)
            raise IllegalTableSizeUpdate()  #295 (line in Coconut source)
        entry, end = _read_literal(table, 6 if first & 64 else 4, data, at)  #296 (line in Coconut source)
        so_far.append((entry[2], entry[1]))  # NOQA (only decoded has this list)  #297 (line in Coconut source)
        try:  #298 (line in Coconut source)
            _coconut_tre_check_0 = _read_fields is _coconut_recursive_func_3  #298 (line in Coconut source)
        except _coconut.NameError:  #298 (line in Coconut source)
            _coconut_tre_check_0 = False  #298 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #298 (line in Coconut source)
            (table, so_far, data, at,) = (  #298 (line in Coconut source)
                inserted(entry, table) if first & 64 else table, so_far, data, end,)  #299 (line in Coconut source)
            continue  #298 (line in Coconut source)
        else:  #298 (line in Coconut source)
            return _coconut_tail_call_of(_read_fields)(  #298 (line in Coconut source)
                inserted(entry, table) if first & 64 else table, so_far, data, end)  #299 (line in Coconut source)
        return None  #279 (line in Coconut source)


_coconut_recursive_func_3 = _read_fields  #279 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_fields)  #279 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def _read_updates(  #303 (line in Coconut source)
    allowed: Size,  #304 (line in Coconut source)
    limits: _coconut.typing.Optional[(_coconut.typing.Tuple[Size, Size])],  #305 (line in Coconut source)
    data: bytes,  #306 (line in Coconut source)
    at: int) -> (  #307 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Optional[(_coconut.typing.Tuple[Size, Size])], int]):  #308 (line in Coconut source)
    """The smallest and the last of the table's sizes at the start, and where the fields are."""  #309 (line in Coconut source)
    while True:  #303 (line in Coconut source)
        if at >= len(data) or data[at] & 224 != 32:  #310 (line in Coconut source)
            return (limits, at)  #311 (line in Coconut source)
        size, after = _read_integer(5, data[at], data, at + 1)  #312 (line in Coconut source)
        if size > allowed:  #313 (line in Coconut source)
            raise TooLargeTableSize()  #314 (line in Coconut source)
        try:  #315 (line in Coconut source)
            _coconut_tre_check_0 = _read_updates is _coconut_recursive_func_4  #315 (line in Coconut source)
        except _coconut.NameError:  #315 (line in Coconut source)
            _coconut_tre_check_0 = False  #315 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #315 (line in Coconut source)
            (allowed, limits, data, at,) = (  #315 (line in Coconut source)
                allowed, (size if limits is None else min(limits[0], size), size), data, after,)  #316 (line in Coconut source)
            continue  #315 (line in Coconut source)
        else:  #315 (line in Coconut source)
            return _coconut_tail_call_of(_read_updates)(  #315 (line in Coconut source)
                allowed, (size if limits is None else min(limits[0], size), size), data, after)  #316 (line in Coconut source)
        return None  #303 (line in Coconut source)


_coconut_recursive_func_4 = _read_updates  #303 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_updates)  #303 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def _decoded(allowed: Size, table: Table, data: bytes) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[TokenHeader], Table]):  #320 (line in Coconut source)
    limits, start = _read_updates(allowed, None, data, 0)  #321 (line in Coconut source)
    return _coconut_tail_call_of(_read_fields)(  #322 (line in Coconut source)
        table if limits is None else (resized)(limits[1], (resized)(limits[0], table)), [],  #323 (line in Coconut source)
        data,  #325 (line in Coconut source)
        start)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #320 (line in Coconut source)


@do  #330 (line in Coconut source)
@_coconut_lazy_annotated  #331 (line in Coconut source)
async def _decode(table: DynamicTable, data: bytes) -> IO[TokenHeaderList]:  #331 (line in Coconut source)
    allowed = await allowedSize(table)  #332 (line in Coconut source)
    before = await readIORef(table.contents)  #333 (line in Coconut source)
    fields, after = await IO(lambda: _decoded(allowed, before, data))  #334 (line in Coconut source)
    await writeIORef(table.contents, after)  #335 (line in Coconut source)
    return IO.__pure__(fields)  #336 (line in Coconut source)



@_coconut_tco  #339 (line in Coconut source)
def decodeHeader(table: DynamicTable, data: bytes) -> IO[_coconut.typing.Sequence[Header]]:  #339 (line in Coconut source)
    """
    decodeHeader :: DynamicTable -> ByteString -> IO [Header]
    -- raises a DecodeError
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(_decode(table, data).__fmap__)(  #344 (line in Coconut source)
        lambda fields: [(token.tokenKey, value) for token, value in fields])  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHeader)  #339 (line in Coconut source)


@do  #349 (line in Coconut source)
@_coconut_lazy_annotated  #350 (line in Coconut source)
async def decodeTokenHeader(table: DynamicTable, data: bytes) -> IO[TokenHeaderTable]:  #350 (line in Coconut source)
    """
    decodeTokenHeader :: DynamicTable -> ByteString -> IO TokenHeaderTable
    -- as HTTP/2 wants them: the names that start with a colon first and once,
    --  no upper case, and cookies in one field; raises a DecodeError, and then
    --  the table is right for the next ones still
    """  #356 (line in Coconut source)
    fields = await _decode(table, data)  #357 (line in Coconut source)
    limit = await getHeaderListSizeLimit(table)  #358 (line in Coconut source)
    await when(maybe(False, (_coconut_left_section(_coconut.operator.gt, _size_of(fields))), limit), throwIO(TooLargeHeader()))  #359 (line in Coconut source)
    return IO(lambda: _checked(fields))  #360 (line in Coconut source)



def _size_of(fields: TokenHeaderList) -> int:  #363 (line in Coconut source)
    return sum([  #363 (line in Coconut source)
        len(token.tokenKey.original) + len(value) + 32 for token, value in fields])  #364 (line in Coconut source)


#: -- of those without a colon
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size_of)  #363 (line in Coconut source)


_HEADER_LIMIT = 201  #369 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def _checked(fields: TokenHeaderList) -> TokenHeaderTable:  #372 (line in Coconut source)
    if TYPE_CHECKING:  #373 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(token.isPseudo) for [token, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #373 (line in Coconut source)
    else:  #373 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #373 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #373 (line in Coconut source)
            if TYPE_CHECKING:  #373 (line in Coconut source)
                _coconut_match_set_name_token = _coconut.unmatched  #373 (line in Coconut source)
                token = _coconut.unmatched  #373 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #373 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #373 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #373 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((token, _))', _coconut_match_args, _coconut_match_kwargs)  #373 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[0]  #373 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2)):  #373 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((token, _))', _coconut_match_args, _coconut_match_kwargs)  #373 (line in Coconut source)
            _coconut_match_set_name_token = _coconut_match_temp_16[0]  #373 (line in Coconut source)
            if _coconut_match_kwargs:  #373 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((token, _))', _coconut_match_args, _coconut_match_kwargs)  #373 (line in Coconut source)
            token = _coconut_match_set_name_token  #373 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #373 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((token, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #373 (line in Coconut source)
            return token.isPseudo  #373 (line in Coconut source)

    pseudo = tuple(takewhile((((lambda _coconut_lambda_arg_0: ([(token.isPseudo) for [token, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), fields))  #373 (line in Coconut source)
    normal = fields[len(pseudo):]  #374 (line in Coconut source)
    if (  #375 (line in Coconut source)
        any([isMaxTokenIx(token.tokenIx) for token, _ in pseudo])  #376 (line in Coconut source)
        or len(set([token.tokenIx for token, _ in pseudo])) < len(pseudo)  #377 (line in Coconut source)
        or any([_is_illegal(token) for token, _ in normal])):  #378 (line in Coconut source)
        raise IllegalHeaderName()  #380 (line in Coconut source)
    if len(normal) > _HEADER_LIMIT:  #381 (line in Coconut source)
        raise TooLargeHeader()  #382 (line in Coconut source)
    cookies = [value for token, value in normal if token is tokenCookie]  #383 (line in Coconut source)
    return _coconut_tail_call_of(tokenHeaderTable)(  #384 (line in Coconut source)
        fields  #385 (line in Coconut source)
        if not cookies  #386 (line in Coconut source)
        else [  #387 (line in Coconut source)
            *pseudo,  #388 (line in Coconut source)
            (tokenCookie, b"; ".join(cookies)),  #389 (line in Coconut source)
            *[(token, value) for token, value in normal if token is not tokenCookie]])  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #372 (line in Coconut source)


def _is_illegal(token: Token) -> bool:  #395 (line in Coconut source)
    _coconut_where_name_0 = token.tokenKey.original  #398 (line in Coconut source)


    return (token.isPseudo or not _coconut_where_name_0 or (isMaxTokenIx(token.tokenIx) and _coconut_where_name_0 != _coconut_where_name_0.lower()))  #396 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_illegal)  #395 (line in Coconut source)


__all__ = [  #401 (line in Coconut source)
    "BufferOverrun",  #402 (line in Coconut source)
    "decodeHeader",  #403 (line in Coconut source)
    "decodeInteger",  #404 (line in Coconut source)
    "decodeTokenHeader",  #405 (line in Coconut source)
    "encodeHeader",  #406 (line in Coconut source)
    "encodeInteger",  #407 (line in Coconut source)
    "encodeString",  #408 (line in Coconut source)
    "encodeTokenHeader",  #409 (line in Coconut source)
    "integerLimit"]  #410 (line in Coconut source)
