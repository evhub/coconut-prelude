#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x481455a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Machine/Runner.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Runner: folds of everything that a machine gives.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.classes import mappend  #7 (line in Coconut source)
from prelude.base.classes import mempty  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Data.Machine.Type import Acting  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Machine.Type import Await  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Machine.Type import foldlT  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Machine.Type import force  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Machine.Type import runT  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Machine.Type import runT_  # NOQA (re-exported)  #9 (line in Coconut source)

if TYPE_CHECKING:  #11 (line in Coconut source)
    _M = _coconut.TypeAliasType("_M", 'MachineT[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    _M = _coconut_type_alias('_M', 'MachineT[T.Any, T.Any]', _coconut.globals())  #11 (line in Coconut source)



@_coconut_tco  #14 (line in Coconut source)
def foldrT(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, m: _M) -> T.Any:  #14 (line in Coconut source)
    """
    foldrT :: Monad m => (o -> b -> b) -> b -> MachineT m k o -> m b
    """  #17 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda xs: reduce((lambda acc, y: func(y, acc)), reversed(xs), x), runT(m))  #18 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrT)  #14 (line in Coconut source)


@_coconut_tco  #21 (line in Coconut source)
def foldMapT(func: _coconut.typing.Callable[[T.Any], T.Any], m: _M) -> T.Any:  #21 (line in Coconut source)
    """
    foldMapT :: (Monad m, Monoid r) => (o -> r) -> MachineT m k o -> m r
    """  #24 (line in Coconut source)
    return _coconut_tail_call_of(foldlT)((lambda acc, x: (mappend)(acc, func(x))), mempty, m)  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapT)  #21 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def foldT(m: _M) -> T.Any:  #28 (line in Coconut source)
    """
    foldT :: (Monad m, Monoid o) => MachineT m k o -> m o
    """  #31 (line in Coconut source)
    return _coconut_tail_call_of(foldMapT)(ident, m)  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldT)  #28 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def runT1(m: _M) -> T.Any:  #35 (line in Coconut source)
    """
    runT1 :: Monad m => MachineT m k o -> m (Maybe o)
    -- the first thing that a machine gives, which is as far as it's run
    """  #39 (line in Coconut source)
    while True:  #35 (line in Coconut source)
        _coconut_case_match_to_0 = force(m)  #39 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #41 (line in Coconut source)
        if TYPE_CHECKING:  #41 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #41 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #41 (line in Coconut source)
            x = _coconut_sentinel  #41 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Yield):  #41 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #41 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #41 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #41 (line in Coconut source)
                _coconut_case_match_check_0 = True  #41 (line in Coconut source)
        if _coconut_case_match_check_0:  #41 (line in Coconut source)
            x = _coconut_match_set_name_x  #41 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #41 (line in Coconut source)
            return _coconut_tail_call_of(pure)(Just(x))  #42 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #43 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_sentinel  #43 (line in Coconut source)
                otherwise = _coconut_sentinel  #43 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Await):  #43 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Await, 'Await', 3)  # type: _coconut_matched_fields  #43 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #43 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_1[2]  #43 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_case_match_check_0:  #43 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #43 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #43 (line in Coconut source)
                try:  #44 (line in Coconut source)
                    _coconut_tre_check_0 = runT1 is _coconut_recursive_func_0  #44 (line in Coconut source)
                except _coconut.NameError:  #44 (line in Coconut source)
                    _coconut_tre_check_0 = False  #44 (line in Coconut source)
                if _coconut_tre_check_0:  #44 (line in Coconut source)
                    (m,) = (otherwise,)  #44 (line in Coconut source)
                    continue  #44 (line in Coconut source)
                else:  #44 (line in Coconut source)
                    return _coconut_tail_call_of(runT1)(otherwise)  #44 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #45 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #45 (line in Coconut source)
                action = _coconut_sentinel  #45 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Acting):  #45 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #45 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #45 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_2[0]  #45 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_case_match_check_0:  #45 (line in Coconut source)
                action = _coconut_match_set_name_action  #45 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #45 (line in Coconut source)
                return _coconut_tail_call_of((bind))(action, runT1)  #46 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #47 (line in Coconut source)
            return _coconut_tail_call_of(pure)(nothing)  #48 (line in Coconut source)
        return None  #35 (line in Coconut source)

_coconut_recursive_func_0 = runT1  #35 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runT1)  #35 (line in Coconut source)


__all__ = [  #51 (line in Coconut source)
    "foldlT",  #52 (line in Coconut source)
    "runT",  #53 (line in Coconut source)
    "runT_",  #54 (line in Coconut source)
    "foldrT",  #55 (line in Coconut source)
    "foldMapT",  #56 (line in Coconut source)
    "foldT",  #57 (line in Coconut source)
    "runT1"]  #58 (line in Coconut source)
