#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4df3b883

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Pool/Introspection.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Pool.Introspection (from the resource-pool package): Data.Pool, whose
functions here give a Resource, with where it came from and how long that took.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Exception import mask  #12 (line in Coconut source)
from prelude.Control.Exception import mask_  #12 (line in Coconut source)
from prelude.Control.Exception import onException  #12 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #13 (line in Coconut source)
from prelude.Data.Pool.Internal import Acquisition  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Pool.Internal import Delayed  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Pool.Internal import Immediate  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Pool.Internal import LocalPool  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Pool.Internal import Pool  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Pool.Internal import PoolConfig  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Pool.Internal import Resource  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Pool.Internal import defaultPoolConfig  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Pool.Internal import destroyAllResources  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Pool.Internal import destroyResource  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Pool.Internal import newPool  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Pool.Internal import putResource  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Pool.Internal import setNumStripes  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Pool.Internal import setPoolLabel  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Pool.Internal import takeFrom  # NOQA (re-exported)  #14 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def takeResource(pool: Pool[_coconut_typevar_A_0]) -> IO[(_coconut.typing.Tuple[Resource[_coconut_typevar_A_0], LocalPool[_coconut_typevar_A_0]])]:  #33 (line in Coconut source)
    """
    takeResource :: Pool a -> IO (Resource a, LocalPool a)
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(fmap(fromJust, takeFrom(pool, True)))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeResource)  #33 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #40 (line in Coconut source)

@_coconut_tco  #43 (line in Coconut source)
def tryTakeResource(pool: Pool[_coconut_typevar_A_1]) -> IO[Maybe[(_coconut.typing.Tuple[Resource[_coconut_typevar_A_1], LocalPool[_coconut_typevar_A_1]])]]:  #40 (line in Coconut source)
    """
    tryTakeResource :: Pool a -> IO (Maybe (Resource a, LocalPool a))
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(takeFrom(pool, False))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryTakeResource)  #40 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #47 (line in Coconut source)

@_coconut_tco  #53 (line in Coconut source)
def _using(  #47 (line in Coconut source)
    pool: Pool[_coconut_typevar_A_2],  #48 (line in Coconut source)
    wait: bool,  #49 (line in Coconut source)
    action: _coconut.typing.Callable[[Resource[_coconut_typevar_A_2]], IO[_coconut_typevar_B_0]],  #50 (line in Coconut source)
    restore: _coconut.typing.Callable[[IO[T.Any]], IO[T.Any]]  #51 (line in Coconut source)
    ) -> IO[Maybe[_coconut_typevar_B_0]]:  #52 (line in Coconut source)
    return _coconut_tail_call_of((bind))(takeFrom(pool, wait), _coconut_partial(_use_taken, pool, action, restore))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_using)  #47 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #57 (line in Coconut source)

@do  #56 (line in Coconut source)
async def _use_taken(  #57 (line in Coconut source)
    pool: Pool[_coconut_typevar_A_3],  #58 (line in Coconut source)
    action: _coconut.typing.Callable[[Resource[_coconut_typevar_A_3]], IO[_coconut_typevar_B_1]],  #59 (line in Coconut source)
    restore: _coconut.typing.Callable[[IO[T.Any]], IO[T.Any]],  #60 (line in Coconut source)
    taken: Maybe[(_coconut.typing.Tuple[Resource[_coconut_typevar_A_3], LocalPool[_coconut_typevar_A_3]])]  #61 (line in Coconut source)
    ) -> IO[Maybe[_coconut_typevar_B_1]]:  #62 (line in Coconut source)
    _coconut_case_match_to_0 = taken  #63 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
    if TYPE_CHECKING:  #64 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #64 (line in Coconut source)
        _coconut_match_set_name_res = _coconut_sentinel  #64 (line in Coconut source)
        _coconut_match_set_name_local = _coconut_sentinel  #64 (line in Coconut source)
        res = _coconut_sentinel  #64 (line in Coconut source)
        local = _coconut_sentinel  #64 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #64 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #64 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #64 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #64 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_1[0]  #64 (line in Coconut source)
                _coconut_match_set_name_local = _coconut_match_temp_1[1]  #64 (line in Coconut source)
                _coconut_case_match_check_0 = True  #64 (line in Coconut source)
    if _coconut_case_match_check_0:  #64 (line in Coconut source)
        res = _coconut_match_set_name_res  #64 (line in Coconut source)
        local = _coconut_match_set_name_local  #64 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #64 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((res, local))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #64 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #64 (line in Coconut source)
        result = await (  #65 (line in Coconut source)
            (onException)(  #67 (line in Coconut source)
            restore(action(res)),  #66 (line in Coconut source)
            destroyResource(pool, local, res.resource)))  #67 (line in Coconut source)
        await putResource(local, res.resource)  #69 (line in Coconut source)
        return pure(Just(result))  #70 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #71 (line in Coconut source)
        if TYPE_CHECKING:  #71 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #71 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #71 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #71 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #71 (line in Coconut source)
                _coconut_case_match_check_0 = True  #71 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #71 (line in Coconut source)
            return pure(nothing)  #72 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #63 (line in Coconut source)
        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #63 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #63 (line in Coconut source)
                _coconut.match_already_handled()  #63 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #63 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #63 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_0))[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #63 (line in Coconut source)
                    _coconut.match_already_handled()  #63 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #63 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #63 (line in Coconut source)
            else:  #63 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #63 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #63 (line in Coconut source)
            try: assert not _coconut.isinstance(taken, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #63 (line in Coconut source)
            finally: pass  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_use_taken)  #56 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def withResource(pool: Pool[_coconut_typevar_A_4], action: _coconut.typing.Callable[[Resource[_coconut_typevar_A_4]], IO[_coconut_typevar_B_2]]) -> IO[_coconut_typevar_B_2]:  #75 (line in Coconut source)
    """
    withResource :: Pool a -> (Resource a -> IO r) -> IO r
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(fromJust, T.cast(T.Any, mask(_coconut_partial(_using, pool, True, action))))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResource)  #75 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def tryWithResource(pool: Pool[_coconut_typevar_A_5], action: _coconut.typing.Callable[[Resource[_coconut_typevar_A_5]], IO[_coconut_typevar_B_3]]) -> IO[Maybe[_coconut_typevar_B_3]]:  #82 (line in Coconut source)
    """
    tryWithResource :: Pool a -> (Resource a -> IO r) -> IO (Maybe r)
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(mask)(_coconut_partial(_using, pool, False, action))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryWithResource)  #82 (line in Coconut source)


__all__ = [  #89 (line in Coconut source)
    "Pool",  #90 (line in Coconut source)
    "LocalPool",  #91 (line in Coconut source)
    "newPool",  #92 (line in Coconut source)
    "PoolConfig",  #93 (line in Coconut source)
    "defaultPoolConfig",  #94 (line in Coconut source)
    "setNumStripes",  #95 (line in Coconut source)
    "setPoolLabel",  #96 (line in Coconut source)
    "Resource",  #97 (line in Coconut source)
    "Acquisition",  #98 (line in Coconut source)
    "Immediate",  #99 (line in Coconut source)
    "Delayed",  #100 (line in Coconut source)
    "withResource",  #101 (line in Coconut source)
    "takeResource",  #102 (line in Coconut source)
    "tryWithResource",  #103 (line in Coconut source)
    "tryTakeResource",  #104 (line in Coconut source)
    "putResource",  #105 (line in Coconut source)
    "destroyResource",  #106 (line in Coconut source)
    "destroyAllResources"]  #107 (line in Coconut source)
