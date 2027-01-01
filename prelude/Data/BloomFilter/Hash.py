#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x61c7e43f

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Data/BloomFilter/Hash.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.BloomFilter.Hash (from the bloomfilter package): Bob Jenkins's lookup3
hashes, which are the same every time that a program runs, and the same as
Haskell's.

    hash32("hello"), hash64("hello")
    cheapHashes(3, "hello")               # three hashes for little more than the price of one

Instances: bools, ints, floats, strs, bytes, (), pairs and other tuples, lists,
Maybe, Either, and Ordering. A type of your own is Hashable if it has
__hashSalt32__(salt), and it can have a better __hashSalt64__(salt) too, which
is otherwise made of two of the others.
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)
from struct import iter_unpack as _iter_unpack  #16 (line in Coconut source)
from struct import pack as _pack  #16 (line in Coconut source)

from prelude.base.classes import _is_plain_tuple  #18 (line in Coconut source)
from prelude.base.instances import defines  #19 (line in Coconut source)
from prelude.base.instances import method  #19 (line in Coconut source)
from prelude.base.instances import noInstance  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import Ordering  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.base.enum import fromEnum  #21 (line in Coconut source)


class Hashable(T.Protocol):  #24 (line in Coconut source)
    """
    class Hashable a where
        hashIO32 :: a -> Word32 -> IO Word32
        hashIO64 :: a -> Word64 -> IO Word64
    """  #29 (line in Coconut source)
    def __hashSalt32__(self, salt: int, /) -> int:  #30 (line in Coconut source)
        ...  #30 (line in Coconut source)


    # lookup3 (which Bob Jenkins put in the public domain), on 32-bit words:


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #30 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #30 (line in Coconut source)

if TYPE_CHECKING:  #35 (line in Coconut source)
    _Words = _coconut.TypeAliasType("_Words", '(_coconut.typing.Tuple[int, int, int])')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _Words = _coconut_type_alias('_Words', '(_coconut.typing.Tuple[int, int, int])', _coconut.globals())  #35 (line in Coconut source)


_M = 0xFFFFFFFF  #37 (line in Coconut source)


def _rot(x: int, k: int) -> int:  #40 (line in Coconut source)
    return (x << k | x >> (32 - k)) & _M  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rot)  #40 (line in Coconut source)


def _mix(state: _Words, block: _Words) -> _Words:  #43 (line in Coconut source)
    """Adds three words to the state, and scatters their bits."""  #44 (line in Coconut source)
    a, b, c = ((x + y) & _M for x, y in zip(state, block))  #45 (line in Coconut source)
    a1 = (a - c & _M) ^ _rot(c, 4)  #46 (line in Coconut source)
    c1 = c + b & _M  #47 (line in Coconut source)
    b1 = (b - a1 & _M) ^ _rot(a1, 6)  #48 (line in Coconut source)
    a2 = a1 + c1 & _M  #49 (line in Coconut source)
    c2 = (c1 - b1 & _M) ^ _rot(b1, 8)  #50 (line in Coconut source)
    b2 = b1 + a2 & _M  #51 (line in Coconut source)
    a3 = (a2 - c2 & _M) ^ _rot(c2, 16)  #52 (line in Coconut source)
    c3 = c2 + b2 & _M  #53 (line in Coconut source)
    b3 = (b2 - a3 & _M) ^ _rot(a3, 19)  #54 (line in Coconut source)
    a4 = a3 + c3 & _M  #55 (line in Coconut source)
    c4 = (c3 - b3 & _M) ^ _rot(b3, 4)  #56 (line in Coconut source)
    return a4, b3 + a4 & _M, c4  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mix)  #43 (line in Coconut source)


def _final(state: _Words, block: _Words) -> _Words:  #60 (line in Coconut source)
    """Adds the last three words, and makes every bit of c depend on every bit of the state."""  #61 (line in Coconut source)
    a, b, c = ((x + y) & _M for x, y in zip(state, block))  #62 (line in Coconut source)
    c1 = (c ^ b) - _rot(b, 14) & _M  #63 (line in Coconut source)
    a1 = (a ^ c1) - _rot(c1, 11) & _M  #64 (line in Coconut source)
    b1 = (b ^ a1) - _rot(a1, 25) & _M  #65 (line in Coconut source)
    c2 = (c1 ^ b1) - _rot(b1, 16) & _M  #66 (line in Coconut source)
    a2 = (a1 ^ c2) - _rot(c2, 4) & _M  #67 (line in Coconut source)
    b2 = (b1 ^ a2) - _rot(a2, 14) & _M  #68 (line in Coconut source)
    return a2, b2, (c2 ^ b2) - _rot(b2, 24) & _M  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_final)  #60 (line in Coconut source)


def _lookup3(key: bytes, low: int, high: int) -> (_coconut.typing.Tuple[int, int]):  #72 (line in Coconut source)
    """hashlittle2: two hashes of the bytes, from two seeds. The first is hashlittle's, if high is 0."""  #73 (line in Coconut source)
    start = 0xDEADBEEF + len(key) + low & _M  #74 (line in Coconut source)
    state = (start, start, start + high & _M)  #75 (line in Coconut source)
    if not key:  #76 (line in Coconut source)
        return state[2], state[1]  #77 (line in Coconut source)
    *blocks, last = _iter_unpack("<3I", key.ljust(-(-len(key) // 12) * 12, b"\0"))  #78 (line in Coconut source)
    _, b, c = _final(reduce(_mix, blocks, state), last)  #79 (line in Coconut source)
    return c, b  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup3)  #72 (line in Coconut source)


def _hash32(key: bytes, salt: int) -> int:  #83 (line in Coconut source)
    return _lookup3(key, salt, 0)[0]  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash32)  #83 (line in Coconut source)


def _hash64(key: bytes, salt: int) -> int:  #86 (line in Coconut source)
    _coconut_where_c_0, _coconut_where_b_0 = _lookup3(key, salt & _M, salt >> 32)  #87 (line in Coconut source)


    # What each type's bytes are:


    return _coconut_where_c_0 | _coconut_where_b_0 << 32  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash64)  #86 (line in Coconut source)


if TYPE_CHECKING:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def _stored(x: T.Any) -> _coconut.typing.Optional[bytes]:  #93 (line in Coconut source)
        """The bytes that Haskell keeps something in, or None if it isn't Storable."""  #93 (line in Coconut source)

        if _coconut.isinstance(x, bytes):  #96 (line in Coconut source)
            _coconut_case_x_0 = x  #96 (line in Coconut source)
            return _coconut_case_x_0  #96 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #97 (line in Coconut source)
            _coconut_case_x_1 = x  #97 (line in Coconut source)
            return _pack("<i", _coconut_case_x_1)  #97 (line in Coconut source)
        _coconut_case_item_0 = x  #98 (line in Coconut source)
        if _coconut.bool():  #98 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, int)  #98 (line in Coconut source)
            n = _coconut_case_item_0  #98 (line in Coconut source)
            if -2**63 <= n < 2**63:  #98 (line in Coconut source)
                return _pack("<q", n)  #98 (line in Coconut source)
        if _coconut.isinstance(x, float):  #99 (line in Coconut source)
            _coconut_case_x_2 = x  #99 (line in Coconut source)
            return _pack("<d", _coconut_case_x_2)  #99 (line in Coconut source)
        if _coconut.isinstance(x, str):  #100 (line in Coconut source)
            s = x  #100 (line in Coconut source)
            return s.encode("utf-32-le", "surrogatepass")  #100 (line in Coconut source)
        return None  #101 (line in Coconut source)


else:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_coconut.typing.Optional[bytes]'})  #93 (line in Coconut source)
    def _stored(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """The bytes that Haskell keeps something in, or None if it isn't Storable."""  #93 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #93 (line in Coconut source)
        if not _coconut_match_check_0:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #96 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, bytes):  #96 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #96 (line in Coconut source)
                    if not _coconut_match_kwargs:  #96 (line in Coconut source)
                        _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                x = _coconut_match_set_name_x  #96 (line in Coconut source)

                return x  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #97 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, bool):  #97 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                x = _coconut_match_set_name_x  #97 (line in Coconut source)

                return _coconut_tail_call_of(_pack)("<i", x)  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #98 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_2, int):  #98 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_2  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                n = _coconut_match_set_name_n  #98 (line in Coconut source)
                if -2**63 <= n < 2**63:  #98 (line in Coconut source)

                    return _coconut_tail_call_of(_pack)("<q", n)  #98 (line in Coconut source)
                else:  #98 (line in Coconut source)
                    _coconut_match_check_0 = False  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #99 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, float):  #99 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                x = _coconut_match_set_name_x  #99 (line in Coconut source)

                return _coconut_tail_call_of(_pack)("<d", x)  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #100 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_4, str):  #100 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_4  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  #100 (line in Coconut source)
                        _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                s = _coconut_match_set_name_s  #100 (line in Coconut source)

                return _coconut_tail_call_of(s.encode)("utf-32-le", "surrogatepass")  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)

                return None  #101 (line in Coconut source)



        if _coconut_match_check_0 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stored', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




if TYPE_CHECKING:  #104 (line in Coconut source)
    def _stored_all(xs: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Optional[bytes]:  #104 (line in Coconut source)
        """The bytes of an array of them, if they're all Storable."""  #104 (line in Coconut source)

        _coconut_where_parts_0 = [_stored(x) for x in xs]  #108 (line in Coconut source)


        return None if None in _coconut_where_parts_0 else b"".join(_coconut_where_parts_0)  # type: ignore  #107 (line in Coconut source)

else:  #104 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": '_coconut.typing.Sequence[T.Any]', "return": '_coconut.typing.Optional[bytes]'})  #104 (line in Coconut source)
    def _stored_all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """The bytes of an array of them, if they're all Storable."""  #104 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        if not _coconut_match_check_1:  # type: ignore  #107 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  # type: ignore  #107 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  # type: ignore  #107 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_5  # type: ignore  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #107 (line in Coconut source)
                    _coconut_match_check_1 = True  # type: ignore  #107 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #107 (line in Coconut source)
                xs = _coconut_match_set_name_xs  # type: ignore  #107 (line in Coconut source)

                _coconut_where_parts_0 = [_stored(x) for x in xs]  #108 (line in Coconut source)


                return None if None in _coconut_where_parts_0 else b"".join(_coconut_where_parts_0)  # type: ignore  #107 (line in Coconut source)


        if _coconut_match_check_1 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stored_all', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




def _is_list(xs: T.Any) -> bool:  #111 (line in Coconut source)
    return ((isinstance)(xs, T.Sequence) and not (_coconut.isinstance)(xs, tuple))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_list)  #111 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def _words_of(n: int) -> bytes:  #116 (line in Coconut source)
    """A long int (without its sign), a word at a time."""  #117 (line in Coconut source)
    return _coconut_tail_call_of(n.to_bytes)(-(-n.bit_length() // 32) * 4, "little")  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_words_of)  #116 (line in Coconut source)


if TYPE_CHECKING:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def hashSalt32(salt: int, x: T.Any) -> int:  #121 (line in Coconut source)
        """
    hashSalt32 :: Hashable a => Word32 -> a -> Word32
    """  #121 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        _coconut_case_x_3 = x  #126 (line in Coconut source)
        if (defines)(_coconut_case_x_3, "__hashSalt32__"):  #126 (line in Coconut source)
            return method(_coconut_case_x_3, "__hashSalt32__")(salt)  #126 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #127 (line in Coconut source)
        if _stored(_coconut_case_x_4) is not None:  #127 (line in Coconut source)
            return _hash32(T.cast(bytes, _stored(_coconut_case_x_4)), salt)  #127 (line in Coconut source)
        if _coconut.isinstance(x, int):  #128 (line in Coconut source)
            n = _coconut_sentinel  #128 (line in Coconut source)
            return _hash32(  #128 (line in Coconut source)
                _words_of(abs(n)), salt ^ 0x3ECE731E if n < 0 else salt)  #129 (line in Coconut source)
        _coconut_case_item_1 = x  #131 (line in Coconut source)
        if _coconut.bool():  #132 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_sentinel  #131 (line in Coconut source)
            _coconut_where_stored_0 = _stored_all(_coconut_case_xs_0)  #134 (line in Coconut source)
            return (reduce(hashSalt32, _coconut_case_xs_0, salt) if _coconut_where_stored_0 is None else _hash32(_coconut_where_stored_0, salt))  #132 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #135 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.abc.Sequence) and not _coconut.isinstance(x, (_coconut.str, _coconut.bytes)) and _coconut.len(x) == 0:  #135 (line in Coconut source)
            return salt  #135 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #136 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #136 (line in Coconut source)
            return salt  #136 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #137 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #137 (line in Coconut source)
            return hashSalt32(salt, _coconut_case_x_5)  #137 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #138 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #138 (line in Coconut source)
            return hashSalt32(salt, _coconut_case_x_6)  #138 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #139 (line in Coconut source)
            y = _coconut_sentinel  #139 (line in Coconut source)
            return hashSalt32(salt + 1 & _M, y)  #139 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Ordering, _coconut.typing.cast(Ordering, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #140 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #140 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #140 (line in Coconut source)
            return hashSalt32(salt, fromEnum(_coconut_case_x_7))  #140 (line in Coconut source)
        _coconut_case_item_2 = x  #141 (line in Coconut source)
        if _coconut.bool():  #141 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_sentinel  #141 (line in Coconut source)
            return reduce(hashSalt32, _coconut_case_xs_1, salt)  #141 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #142 (line in Coconut source)
        return noInstance("Hashable", _coconut_case_x_8)  #142 (line in Coconut source)


else:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_match_params('0 salt, x', {"salt": 'int', "x": 'T.Any', "return": 'int'})  #121 (line in Coconut source)
    def hashSalt32(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
        """
    hashSalt32 :: Hashable a => Word32 -> a -> Word32
    """  #121 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #121 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #121 (line in Coconut source)
        while True:  #121 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #121 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #121 (line in Coconut source)
            if not _coconut_match_check_2:  #126 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #126 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #126 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_6  #126 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                        _coconut_match_check_2 = True  #126 (line in Coconut source)
                if _coconut_match_check_2:  #126 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #126 (line in Coconut source)
                    x = _coconut_match_set_name_x  #126 (line in Coconut source)
                    if (defines)(x, "__hashSalt32__"):  #126 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__hashSalt32__"))(salt)  #126 (line in Coconut source)
                    else:  #126 (line in Coconut source)
                        _coconut_match_check_2 = False  #126 (line in Coconut source)

            if not _coconut_match_check_2:  #127 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #127 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #127 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_8  #127 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #127 (line in Coconut source)
                    if not _coconut_match_kwargs:  #127 (line in Coconut source)
                        _coconut_match_check_2 = True  #127 (line in Coconut source)
                if _coconut_match_check_2:  #127 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #127 (line in Coconut source)
                    x = _coconut_match_set_name_x  #127 (line in Coconut source)
                    if _stored(x) is not None:  #127 (line in Coconut source)

                        return _coconut_tail_call_of(_hash32)(T.cast(bytes, _stored(x)), salt)  #127 (line in Coconut source)
                    else:  #127 (line in Coconut source)
                        _coconut_match_check_2 = False  #127 (line in Coconut source)

            if not _coconut_match_check_2:  #128 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #128 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #128 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_10  #128 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_11, int):  #128 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_11  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_2 = True  #128 (line in Coconut source)
                if _coconut_match_check_2:  #128 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #128 (line in Coconut source)
                    n = _coconut_match_set_name_n  #128 (line in Coconut source)

                    return _coconut_tail_call_of(_hash32)(  #128 (line in Coconut source)
                        _words_of(abs(n)), salt ^ 0x3ECE731E if n < 0 else salt)  #129 (line in Coconut source)

            if not _coconut_match_check_2:  #131 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #131 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #131 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_12  #131 (line in Coconut source)
                    if (_is_list)(_coconut_match_temp_13):  #131 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_13  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_2 = True  #131 (line in Coconut source)
                if _coconut_match_check_2:  #131 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #131 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #131 (line in Coconut source)

                    _coconut_where_stored_0 = _stored_all(xs)  #134 (line in Coconut source)
                    if _coconut_where_stored_0 is None:  #132 (line in Coconut source)
                        return reduce(hashSalt32, xs, salt)  #132 (line in Coconut source)
                    return _coconut_tail_call_of(_hash32)(_coconut_where_stored_0, salt)  #132 (line in Coconut source)


            if not _coconut_match_check_2:  #135 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("salt" not in _coconut_match_kwargs):  #135 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_args[0]  #135 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #135 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 0):  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_2 = True  #135 (line in Coconut source)
                if _coconut_match_check_2:  #135 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #135 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #135 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(salt, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)

                    return salt  #135 (line in Coconut source)

            if not _coconut_match_check_2:  #136 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #136 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("salt" not in _coconut_match_kwargs):  #136 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_args[0]  #136 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #136 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #136 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #136 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #136 (line in Coconut source)
                            if not _coconut_match_kwargs:  #136 (line in Coconut source)
                                _coconut_match_check_2 = True  #136 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #136 (line in Coconut source)
                            _coconut_match_check_2 = None  #136 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, Nothing, 'Nothing', 0, ())  #136 (line in Coconut source)
                if _coconut_match_check_2:  #136 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #136 (line in Coconut source)

                    return salt  #136 (line in Coconut source)

            if not _coconut_match_check_2:  #137 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #137 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("salt" not in _coconut_match_kwargs):  #137 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_args[0]  #137 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #137 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #137 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #137 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_18[0]  #137 (line in Coconut source)
                            if not _coconut_match_kwargs:  #137 (line in Coconut source)
                                _coconut_match_check_2 = True  #137 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #137 (line in Coconut source)
                            _coconut_match_check_2 = None  #137 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_17, Just, 'Just', 1, ())  #137 (line in Coconut source)
                if _coconut_match_check_2:  #137 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #137 (line in Coconut source)
                    x = _coconut_match_set_name_x  #137 (line in Coconut source)

                    try:  #137 (line in Coconut source)
                        _coconut_tre_check_0 = hashSalt32 is _coconut_recursive_func_0  #137 (line in Coconut source)
                    except _coconut.NameError:  #137 (line in Coconut source)
                        _coconut_tre_check_0 = False  #137 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #137 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(salt, x)  #137 (line in Coconut source)
                        continue  #137 (line in Coconut source)
                    else:  #137 (line in Coconut source)
                        return _coconut_tail_call_of(hashSalt32)(salt, x)  #137 (line in Coconut source)


            if not _coconut_match_check_2:  #138 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("salt" not in _coconut_match_kwargs):  #138 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_args[0]  #138 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  #138 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #138 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Left, 'Left', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #138 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_20[0]  #138 (line in Coconut source)
                            if not _coconut_match_kwargs:  #138 (line in Coconut source)
                                _coconut_match_check_2 = True  #138 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #138 (line in Coconut source)
                            _coconut_match_check_2 = None  #138 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_19, Left, 'Left', 1, ())  #138 (line in Coconut source)
                if _coconut_match_check_2:  #138 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #138 (line in Coconut source)
                    x = _coconut_match_set_name_x  #138 (line in Coconut source)

                    try:  #138 (line in Coconut source)
                        _coconut_tre_check_0 = hashSalt32 is _coconut_recursive_func_0  #138 (line in Coconut source)
                    except _coconut.NameError:  #138 (line in Coconut source)
                        _coconut_tre_check_0 = False  #138 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #138 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(salt, x)  #138 (line in Coconut source)
                        continue  #138 (line in Coconut source)
                    else:  #138 (line in Coconut source)
                        return _coconut_tail_call_of(hashSalt32)(salt, x)  #138 (line in Coconut source)


            if not _coconut_match_check_2:  #139 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("salt" not in _coconut_match_kwargs):  #139 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_args[0]  #139 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #139 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #139 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Right, 'Right', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #139 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_22[0]  #139 (line in Coconut source)
                            if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                _coconut_match_check_2 = True  #139 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #139 (line in Coconut source)
                            _coconut_match_check_2 = None  #139 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_21, Right, 'Right', 1, ())  #139 (line in Coconut source)
                if _coconut_match_check_2:  #139 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #139 (line in Coconut source)
                    y = _coconut_match_set_name_y  #139 (line in Coconut source)

                    try:  #139 (line in Coconut source)
                        _coconut_tre_check_0 = hashSalt32 is _coconut_recursive_func_0  #139 (line in Coconut source)
                    except _coconut.NameError:  #139 (line in Coconut source)
                        _coconut_tre_check_0 = False  #139 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #139 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(salt + 1 & _M, y)  #139 (line in Coconut source)
                        continue  #139 (line in Coconut source)
                    else:  #139 (line in Coconut source)
                        return _coconut_tail_call_of(hashSalt32)(salt + 1 & _M, y)  #139 (line in Coconut source)


            if not _coconut_match_check_2:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #140 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #140 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_23  #140 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_24, Ordering):  #140 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_2 = True  #140 (line in Coconut source)
                if _coconut_match_check_2:  #140 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #140 (line in Coconut source)
                    x = _coconut_match_set_name_x  #140 (line in Coconut source)

                    try:  #140 (line in Coconut source)
                        _coconut_tre_check_0 = hashSalt32 is _coconut_recursive_func_0  #140 (line in Coconut source)
                    except _coconut.NameError:  #140 (line in Coconut source)
                        _coconut_tre_check_0 = False  #140 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #140 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(salt, fromEnum(x))  #140 (line in Coconut source)
                        continue  #140 (line in Coconut source)
                    else:  #140 (line in Coconut source)
                        return _coconut_tail_call_of(hashSalt32)(salt, fromEnum(x))  #140 (line in Coconut source)


            if not _coconut_match_check_2:  #141 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #141 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #141 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_25  #141 (line in Coconut source)
                    if (_is_plain_tuple)(_coconut_match_temp_26):  #141 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_26  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_2 = True  #141 (line in Coconut source)
                if _coconut_match_check_2:  #141 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #141 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #141 (line in Coconut source)

                    return reduce(hashSalt32, xs, salt)  #141 (line in Coconut source)

            if not _coconut_match_check_2:  #142 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #142 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #142 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_2 = True  #142 (line in Coconut source)
                if _coconut_match_check_2:  #142 (line in Coconut source)
                    x = _coconut_match_set_name_x  #142 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Hashable", x)  #142 (line in Coconut source)



            if not _coconut_match_check_2:  #121 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def hashSalt32', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #121 (line in Coconut source)
            return None  #121 (line in Coconut source)

    _coconut_recursive_func_0 = hashSalt32  #121 (line in Coconut source)



if TYPE_CHECKING:  #145 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    def hashSalt64(salt: int, x: T.Any) -> int:  #145 (line in Coconut source)
        """
    hashSalt64 :: Hashable a => Word64 -> a -> Word64
    """  #145 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
        _coconut_case_x_9 = x  #150 (line in Coconut source)
        if (defines)(_coconut_case_x_9, "__hashSalt64__"):  #150 (line in Coconut source)
            return method(_coconut_case_x_9, "__hashSalt64__")(salt)  #150 (line in Coconut source)
        _coconut_case_x_10 = _coconut_sentinel  #151 (line in Coconut source)
        if _stored(_coconut_case_x_10) is not None:  #151 (line in Coconut source)
            return _hash64(T.cast(bytes, _stored(_coconut_case_x_10)), salt)  #151 (line in Coconut source)
        _coconut_case_item_3 = x  #152 (line in Coconut source)
        if _coconut.bool():  #152 (line in Coconut source)
            xs = _coconut_sentinel  #152 (line in Coconut source)
            if _stored_all(xs) is not None:  #152 (line in Coconut source)
                return _hash64(  #152 (line in Coconut source)
                    T.cast(bytes, _stored_all(xs)), salt)  #153 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #155 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #155 (line in Coconut source)
            return salt  #155 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #156 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #156 (line in Coconut source)
            return hashSalt64(salt, _coconut_case_x_11)  #156 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #157 (line in Coconut source)
            _coconut_case_x_12 = _coconut_sentinel  #157 (line in Coconut source)
            return hashSalt64(salt, _coconut_case_x_12)  #157 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #158 (line in Coconut source)
            _coconut_case_y_0 = _coconut_sentinel  #158 (line in Coconut source)
            return hashSalt64(salt + 1 & 0xFFFFFFFFFFFFFFFF, _coconut_case_y_0)  #158 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Ordering, _coconut.typing.cast(Ordering, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #159 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #159 (line in Coconut source)
            _coconut_case_x_13 = _coconut_sentinel  #159 (line in Coconut source)
            return hashSalt64(salt, fromEnum(_coconut_case_x_13))  #159 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #160 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.abc.Sequence) and not _coconut.isinstance(x, (_coconut.str, _coconut.bytes)) and _coconut.len(x) == 2:  #160 (line in Coconut source)
            _coconut_case_x_14 = _coconut_case_y_1 = _coconut_sentinel  #160 (line in Coconut source)
            return hashSalt64(hashSalt64(salt, _coconut_case_x_14), _coconut_case_y_1)  #160 (line in Coconut source)
        _coconut_case_x_15 = _coconut_sentinel  #161 (line in Coconut source)
        return hashSalt32(salt >> 32, _coconut_case_x_15) << 32 | hashSalt32(salt & _M, _coconut_case_x_15)  #161 (line in Coconut source)


else:  #145 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    @_coconut_match_params('0 salt, x', {"salt": 'int', "x": 'T.Any', "return": 'int'})  #145 (line in Coconut source)
    def hashSalt64(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)
        """
    hashSalt64 :: Hashable a => Word64 -> a -> Word64
    """  #145 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #145 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #145 (line in Coconut source)
        while True:  #145 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #145 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #145 (line in Coconut source)
            if not _coconut_match_check_3:  #150 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #150 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #150 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_28  #150 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #150 (line in Coconut source)
                    if not _coconut_match_kwargs:  #150 (line in Coconut source)
                        _coconut_match_check_3 = True  #150 (line in Coconut source)
                if _coconut_match_check_3:  #150 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #150 (line in Coconut source)
                    x = _coconut_match_set_name_x  #150 (line in Coconut source)
                    if (defines)(x, "__hashSalt64__"):  #150 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__hashSalt64__"))(salt)  #150 (line in Coconut source)
                    else:  #150 (line in Coconut source)
                        _coconut_match_check_3 = False  #150 (line in Coconut source)

            if not _coconut_match_check_3:  #151 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #151 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #151 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_30  #151 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_3 = True  #151 (line in Coconut source)
                if _coconut_match_check_3:  #151 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #151 (line in Coconut source)
                    x = _coconut_match_set_name_x  #151 (line in Coconut source)
                    if _stored(x) is not None:  #151 (line in Coconut source)

                        return _coconut_tail_call_of(_hash64)(T.cast(bytes, _stored(x)), salt)  #151 (line in Coconut source)
                    else:  #151 (line in Coconut source)
                        _coconut_match_check_3 = False  #151 (line in Coconut source)

            if not _coconut_match_check_3:  #152 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #152 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #152 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_32  #152 (line in Coconut source)
                    if (_is_list)(_coconut_match_temp_33):  #152 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_33  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_3 = True  #152 (line in Coconut source)
                if _coconut_match_check_3:  #152 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #152 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #152 (line in Coconut source)
                    if _stored_all(xs) is not None:  #152 (line in Coconut source)

                        return _coconut_tail_call_of(_hash64)(  #152 (line in Coconut source)
                            T.cast(bytes, _stored_all(xs)), salt)  #153 (line in Coconut source)
                    else:  #152 (line in Coconut source)
                        _coconut_match_check_3 = False  #152 (line in Coconut source)

            if not _coconut_match_check_3:  #155 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #155 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("salt" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_args[0]  #155 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1]  #155 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_34, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #155 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #155 (line in Coconut source)
                            if not _coconut_match_kwargs:  #155 (line in Coconut source)
                                _coconut_match_check_3 = True  #155 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #155 (line in Coconut source)
                            _coconut_match_check_3 = None  #155 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_34, Nothing, 'Nothing', 0, ())  #155 (line in Coconut source)
                if _coconut_match_check_3:  #155 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #155 (line in Coconut source)

                    return salt  #155 (line in Coconut source)

            if not _coconut_match_check_3:  #156 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("salt" not in _coconut_match_kwargs):  #156 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_args[0]  #156 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1]  #156 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #156 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Just, 'Just', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #156 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_37[0]  #156 (line in Coconut source)
                            if not _coconut_match_kwargs:  #156 (line in Coconut source)
                                _coconut_match_check_3 = True  #156 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #156 (line in Coconut source)
                            _coconut_match_check_3 = None  #156 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_36, Just, 'Just', 1, ())  #156 (line in Coconut source)
                if _coconut_match_check_3:  #156 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #156 (line in Coconut source)
                    x = _coconut_match_set_name_x  #156 (line in Coconut source)

                    try:  #156 (line in Coconut source)
                        _coconut_tre_check_0 = hashSalt64 is _coconut_recursive_func_1  #156 (line in Coconut source)
                    except _coconut.NameError:  #156 (line in Coconut source)
                        _coconut_tre_check_0 = False  #156 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #156 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(salt, x)  #156 (line in Coconut source)
                        continue  #156 (line in Coconut source)
                    else:  #156 (line in Coconut source)
                        return _coconut_tail_call_of(hashSalt64)(salt, x)  #156 (line in Coconut source)


            if not _coconut_match_check_3:  #157 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #157 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("salt" not in _coconut_match_kwargs):  #157 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_args[0]  #157 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[1]  #157 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #157 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Left, 'Left', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #157 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_39[0]  #157 (line in Coconut source)
                            if not _coconut_match_kwargs:  #157 (line in Coconut source)
                                _coconut_match_check_3 = True  #157 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #157 (line in Coconut source)
                            _coconut_match_check_3 = None  #157 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_38, Left, 'Left', 1, ())  #157 (line in Coconut source)
                if _coconut_match_check_3:  #157 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #157 (line in Coconut source)
                    x = _coconut_match_set_name_x  #157 (line in Coconut source)

                    try:  #157 (line in Coconut source)
                        _coconut_tre_check_0 = hashSalt64 is _coconut_recursive_func_1  #157 (line in Coconut source)
                    except _coconut.NameError:  #157 (line in Coconut source)
                        _coconut_tre_check_0 = False  #157 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #157 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(salt, x)  #157 (line in Coconut source)
                        continue  #157 (line in Coconut source)
                    else:  #157 (line in Coconut source)
                        return _coconut_tail_call_of(hashSalt64)(salt, x)  #157 (line in Coconut source)


            if not _coconut_match_check_3:  #158 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #158 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("salt" not in _coconut_match_kwargs):  #158 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_args[0]  #158 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[1]  #158 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_40, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #158 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Right, 'Right', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #158 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_41[0]  #158 (line in Coconut source)
                            if not _coconut_match_kwargs:  #158 (line in Coconut source)
                                _coconut_match_check_3 = True  #158 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #158 (line in Coconut source)
                            _coconut_match_check_3 = None  #158 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_40, Right, 'Right', 1, ())  #158 (line in Coconut source)
                if _coconut_match_check_3:  #158 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #158 (line in Coconut source)
                    y = _coconut_match_set_name_y  #158 (line in Coconut source)

                    try:  #158 (line in Coconut source)
                        _coconut_tre_check_0 = hashSalt64 is _coconut_recursive_func_1  #158 (line in Coconut source)
                    except _coconut.NameError:  #158 (line in Coconut source)
                        _coconut_tre_check_0 = False  #158 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #158 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(salt + 1 & 0xFFFFFFFFFFFFFFFF, y)  #158 (line in Coconut source)
                        continue  #158 (line in Coconut source)
                    else:  #158 (line in Coconut source)
                        return _coconut_tail_call_of(hashSalt64)(salt + 1 & 0xFFFFFFFFFFFFFFFF, y)  #158 (line in Coconut source)


            if not _coconut_match_check_3:  #159 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #159 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #159 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_42  #159 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_43, Ordering):  #159 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_43  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_3 = True  #159 (line in Coconut source)
                if _coconut_match_check_3:  #159 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #159 (line in Coconut source)
                    x = _coconut_match_set_name_x  #159 (line in Coconut source)

                    try:  #159 (line in Coconut source)
                        _coconut_tre_check_0 = hashSalt64 is _coconut_recursive_func_1  #159 (line in Coconut source)
                    except _coconut.NameError:  #159 (line in Coconut source)
                        _coconut_tre_check_0 = False  #159 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #159 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(salt, fromEnum(x))  #159 (line in Coconut source)
                        continue  #159 (line in Coconut source)
                    else:  #159 (line in Coconut source)
                        return _coconut_tail_call_of(hashSalt64)(salt, fromEnum(x))  #159 (line in Coconut source)


            if not _coconut_match_check_3:  #160 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #160 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("salt" not in _coconut_match_kwargs):  #160 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_args[0]  #160 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[1]  #160 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_44, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_44) == 2):  #160 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_44[0]  #160 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_44[1]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_3 = True  #160 (line in Coconut source)
                if _coconut_match_check_3:  #160 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #160 (line in Coconut source)
                    x = _coconut_match_set_name_x  #160 (line in Coconut source)
                    y = _coconut_match_set_name_y  #160 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #160 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(salt, (x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)

                    try:  #160 (line in Coconut source)
                        _coconut_tre_check_0 = hashSalt64 is _coconut_recursive_func_1  #160 (line in Coconut source)
                    except _coconut.NameError:  #160 (line in Coconut source)
                        _coconut_tre_check_0 = False  #160 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #160 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(hashSalt64(salt, x), y)  #160 (line in Coconut source)
                        continue  #160 (line in Coconut source)
                    else:  #160 (line in Coconut source)
                        return _coconut_tail_call_of(hashSalt64)(hashSalt64(salt, x), y)  #160 (line in Coconut source)


            if not _coconut_match_check_3:  #161 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("salt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("salt")  #161 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_45  #161 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_46  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_3 = True  #161 (line in Coconut source)
                if _coconut_match_check_3:  #161 (line in Coconut source)
                    salt = _coconut_match_set_name_salt  #161 (line in Coconut source)
                    x = _coconut_match_set_name_x  #161 (line in Coconut source)

                    return hashSalt32(salt >> 32, x) << 32 | hashSalt32(salt & _M, x)  #161 (line in Coconut source)



            if not _coconut_match_check_3:  #145 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def hashSalt64', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #145 (line in Coconut source)
            return None  #145 (line in Coconut source)

    _coconut_recursive_func_1 = hashSalt64  #145 (line in Coconut source)



@_coconut_tco  #164 (line in Coconut source)
def hash32(x: T.Any) -> int:  #164 (line in Coconut source)
    """
    hash32 :: Hashable a => a -> Word32
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(hashSalt32)(0x16FC397C, x)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hash32)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def hash64(x: T.Any) -> int:  #171 (line in Coconut source)
    """
    hash64 :: Hashable a => a -> Word64
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(hashSalt64)(0x16FC397CF62F64D3, x)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hash64)  #171 (line in Coconut source)


def hashes(n: int, x: T.Any) -> _coconut.typing.Sequence[int]:  #178 (line in Coconut source)
    """
    hashes :: Hashable a => Int -> a -> [Word32]
    -- n different hashes of x (cheapHashes is faster, and as good for a Bloom filter)
    """  #182 (line in Coconut source)
    return (  #183 (line in Coconut source)
        (list)(  #187 (line in Coconut source)
        _coconut_iter_getitem(((iterate)(_coconut_complex_partial(hashSalt32, {1: x}, 2, ()), 0x3F56DA2D)), (_coconut.slice(1,  #185 (line in Coconut source)
        n + 1)))))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashes)  #178 (line in Coconut source)


def cheapHashes(n: int, x: T.Any) -> _coconut.typing.Sequence[int]:  #191 (line in Coconut source)
    """
    cheapHashes :: Hashable a => Int -> a -> [Word32]
    -- n different hashes of x, which are all made from one of 64 bits
    """  #195 (line in Coconut source)
    both = hashSalt64(0x9150A946C4A8966E, x)  #196 (line in Coconut source)
    return [(both >> 32) + ((both & _M) >> i) & _M for i in range(n)]  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cheapHashes)  #191 (line in Coconut source)


__all__ = [  #200 (line in Coconut source)
    "Hashable",  #201 (line in Coconut source)
    "hash32",  #202 (line in Coconut source)
    "hash64",  #203 (line in Coconut source)
    "hashSalt32",  #204 (line in Coconut source)
    "hashSalt64",  #205 (line in Coconut source)
    "hashes",  #206 (line in Coconut source)
    "cheapHashes"]  #207 (line in Coconut source)
