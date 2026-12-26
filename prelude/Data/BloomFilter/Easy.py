#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe05c6990

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/BloomFilter/Easy.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.BloomFilter.Easy (from the bloomfilter package): Bloom filters that are as
big as they need to be for how often they may be wrong (see Data.BloomFilter).

    primes = easyList(0.001, takeWhile((. < 1000), map(unPrime, Primes.primes)))
    97 in primes, 99 in primes              # True, and probably False
    suggestSizing(1000, 0.01)               # (16384, 7): the bits and the hashes
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



from math import ceil as _ceil  #10 (line in Coconut source)
from math import log as _log  #10 (line in Coconut source)

from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.Data.BloomFilter import Bloom  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Data.BloomFilter import elem  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Data.BloomFilter import fromList as _fromList  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Data.BloomFilter import length  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Data.BloomFilter import notElem  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Data.BloomFilter.Hash import cheapHashes  #20 (line in Coconut source)
from prelude.Data.BloomFilter.Mutable import _power_of_two  #21 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)

@_coconut_tco  #29 (line in Coconut source)
def easyList(errRate: float, xs: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> Bloom[_coconut_typevar_A_0]:  #24 (line in Coconut source)
    """
    easyList :: Hashable a => Double -> [a] -> Bloom a
    -- a filter of xs, that's wrong about this much (between 0 and 1) of what
    --  isn't there
    """  #29 (line in Coconut source)
    bits, amount = suggestSizing(len(xs), errRate) if xs else (1, 1)  #30 (line in Coconut source)
    return _coconut_tail_call_of(_fromList)(_coconut_partial(cheapHashes, amount), bits, xs)  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(easyList)  #24 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def safeSuggestSizing(capacity: int, errRate: float) -> Either[str, (_coconut.typing.Tuple[int, int])]:  #34 (line in Coconut source)
    """
    safeSuggestSizing :: Int -> Double -> Either String (Int, Int)
    -- how many bits and hashes to have for this many elements
    """  #38 (line in Coconut source)
    if capacity <= 0:  #39 (line in Coconut source)
        return _coconut_tail_call_of(Left)("invalid capacity")  #40 (line in Coconut source)
    if errRate <= 0 or errRate >= 1:  #41 (line in Coconut source)
        return _coconut_tail_call_of(Left)("invalid error rate")  #42 (line in Coconut source)
    needed, amount = min(  #43 (line in Coconut source)
        ((-k * capacity / _log(1 - errRate**(1 / k)), k) for k in range(1, 101)))  #44 (line in Coconut source)
    bits = _power_of_two(_ceil(needed))  #46 (line in Coconut source)
    if bits > 0xFFFFFFFF:  #49 (line in Coconut source)
        return _coconut_tail_call_of(Left)("capacity too large to represent")  #48 (line in Coconut source)
    return _coconut_tail_call_of(Right)((bits, amount))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeSuggestSizing)  #34 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def suggestSizing(capacity: int, errRate: float) -> (_coconut.typing.Tuple[int, int]):  #54 (line in Coconut source)
    """
    suggestSizing :: Int -> Double -> (Int, Int)
    -- safeSuggestSizing, with an ErrorCall if something is wrong
    """  #58 (line in Coconut source)
    _coconut_case_match_to_0 = safeSuggestSizing(capacity, errRate)  #59 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
    if TYPE_CHECKING:  #60 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #60 (line in Coconut source)
        _coconut_match_set_name_sizing = _coconut_sentinel  #60 (line in Coconut source)
        sizing = _coconut_sentinel  #60 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #60 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #60 (line in Coconut source)
            _coconut_match_set_name_sizing = _coconut_match_temp_0[0]  #60 (line in Coconut source)
            _coconut_case_match_check_0 = True  #60 (line in Coconut source)
    if _coconut_case_match_check_0:  #60 (line in Coconut source)
        sizing = _coconut_match_set_name_sizing  #60 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #60 (line in Coconut source)
        return sizing  #60 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #61 (line in Coconut source)
        if TYPE_CHECKING:  #61 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #61 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_sentinel  #61 (line in Coconut source)
            message = _coconut_sentinel  #61 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #61 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #61 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_1[0]  #61 (line in Coconut source)
                _coconut_case_match_check_0 = True  #61 (line in Coconut source)
        if _coconut_case_match_check_0:  #61 (line in Coconut source)
            message = _coconut_match_set_name_message  #61 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #61 (line in Coconut source)
            return _coconut_tail_call_of(error)(f"Data.BloomFilter.Util.suggestSizing: {message}")  #61 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #59 (line in Coconut source)
        if TYPE_CHECKING:  #59 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #59 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #59 (line in Coconut source)
                _coconut.match_already_handled()  #59 (line in Coconut source)
            else:  #59 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #59 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #59 (line in Coconut source)

    raise _coconut_MatchError('match safeSuggestSizing(capacity, errRate):', _coconut_case_match_to_0)  #59 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(suggestSizing)  #54 (line in Coconut source)


__all__ = [  #64 (line in Coconut source)
    "Bloom",  #65 (line in Coconut source)
    "elem",  #66 (line in Coconut source)
    "notElem",  #67 (line in Coconut source)
    "length",  #68 (line in Coconut source)
    "easyList",  #69 (line in Coconut source)
    "safeSuggestSizing",  #70 (line in Coconut source)
    "suggestSizing"]  #71 (line in Coconut source)
