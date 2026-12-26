#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xadad0da2

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Pool/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Pool (the resource-pool package): sharing things that are costly to
make, such as connections to a database, between threads.

    pool = await newPool(defaultPoolConfig(open_("app.db"), close, 60, 10))
    rows = await withResource(pool, db => query_(User, db, "select * from users"))

A resource that isn't used for as long as the pool is configured for is
destroyed. Data.Pool.Introspection says how long it took to get one.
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




if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.Data.Pool.Internal import LocalPool  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.Pool.Internal import Pool  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.Pool.Internal import PoolConfig  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.Pool.Internal import createPool  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.Pool.Internal import defaultPoolConfig  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.Pool.Internal import destroyAllResources  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.Pool.Internal import destroyResource  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.Pool.Internal import newPool  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.Pool.Internal import putResource  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.Pool.Internal import setNumStripes  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Data.Pool.Internal import setPoolLabel  # NOQA (re-exported)  #18 (line in Coconut source)
import prelude.Data.Pool.Introspection as _I  #31 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #34 (line in Coconut source)

@_coconut_tco  #39 (line in Coconut source)
def withResource(pool: Pool[_coconut_typevar_A_0], action: _coconut.typing.Callable[[_coconut_typevar_A_0], IO[_coconut_typevar_B_0]]) -> IO[_coconut_typevar_B_0]:  #34 (line in Coconut source)
    """
    withResource :: Pool a -> (a -> IO r) -> IO r
    -- runs an action with a resource, waiting for one if they're all being
    --  used. It's destroyed if there's an exception, in case that broke it
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(_I.withResource)(pool, _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.resource) if TYPE_CHECKING else _coconut.operator.attrgetter("resource")), (action, 0, False)))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResource)  #34 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #43 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def tryWithResource(pool: Pool[_coconut_typevar_A_1], action: _coconut.typing.Callable[[_coconut_typevar_A_1], IO[_coconut_typevar_B_1]]) -> IO[Maybe[_coconut_typevar_B_1]]:  #43 (line in Coconut source)
    """
    tryWithResource :: Pool a -> (a -> IO r) -> IO (Maybe r)
    -- Nothing if they're all being used
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(_I.tryWithResource)(pool, _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.resource) if TYPE_CHECKING else _coconut.operator.attrgetter("resource")), (action, 0, False)))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryWithResource)  #43 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #51 (line in Coconut source)

def _plain(  #51 (line in Coconut source)
    taken: (_coconut.typing.Tuple[_I.Resource[_coconut_typevar_A_2], LocalPool[_coconut_typevar_A_2]])) -> (  #52 (line in Coconut source)
    _coconut.typing.Tuple[_coconut_typevar_A_2, LocalPool[_coconut_typevar_A_2]]):  #53 (line in Coconut source)
    return (taken[0].resource, taken[1])  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #51 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #56 (line in Coconut source)

@_coconut_tco  #60 (line in Coconut source)
def takeResource(pool: Pool[_coconut_typevar_A_3]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_3, LocalPool[_coconut_typevar_A_3]])]:  #56 (line in Coconut source)
    """
    takeResource :: Pool a -> IO (a, LocalPool a)
    -- a resource, and where to return it to, with putResource or destroyResource
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_plain, _I.takeResource(pool))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeResource)  #56 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def tryTakeResource(pool: Pool[_coconut_typevar_A_4]) -> IO[Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_4, LocalPool[_coconut_typevar_A_4]])]]:  #64 (line in Coconut source)
    """
    tryTakeResource :: Pool a -> IO (Maybe (a, LocalPool a))
    -- Nothing if they're all being used
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(fmap, _plain), T.cast(T.Any, _I.tryTakeResource(pool)))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryTakeResource)  #64 (line in Coconut source)


__all__ = [  #72 (line in Coconut source)
    "Pool",  #73 (line in Coconut source)
    "LocalPool",  #74 (line in Coconut source)
    "newPool",  #75 (line in Coconut source)
    "PoolConfig",  #76 (line in Coconut source)
    "defaultPoolConfig",  #77 (line in Coconut source)
    "setNumStripes",  #78 (line in Coconut source)
    "setPoolLabel",  #79 (line in Coconut source)
    "withResource",  #80 (line in Coconut source)
    "takeResource",  #81 (line in Coconut source)
    "tryWithResource",  #82 (line in Coconut source)
    "tryTakeResource",  #83 (line in Coconut source)
    "putResource",  #84 (line in Coconut source)
    "destroyResource",  #85 (line in Coconut source)
    "destroyAllResources",  #86 (line in Coconut source)
    "createPool"]  #87 (line in Coconut source)
