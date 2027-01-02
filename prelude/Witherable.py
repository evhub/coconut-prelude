#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa16d9d91

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../prelude-source/Witherable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Witherable (the witherable package): Functors that elements can be taken out
of, with or without effects.

    mapMaybe(readMaybe$(?, int), {"a": "1", "b": "x"}) == {"a": 1}
    wither(lookupEnv, names)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split("."))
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #10 (line in Coconut source)

from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.classes import rebuild  #12 (line in Coconut source)
from prelude.base.foldable import traverse  #13 (line in Coconut source)
from prelude.base.foldable import toList  #13 (line in Coconut source)
from prelude.base.instances import defines  #14 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #16 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #16 (line in Coconut source)
from prelude.Data.Traversable.WithIndex import itraverse  #17 (line in Coconut source)


class Filterable(T.Protocol):  #20 (line in Coconut source)
    """
    class Functor f => Filterable f where
        mapMaybe :: (a -> Maybe b) -> f a -> f b
    """  #24 (line in Coconut source)
    def __mapMaybe__(self, func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], /) -> T.Any:  #25 (line in Coconut source)
        ...  #25 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #25 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #25 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    def mapMaybe(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], xs: T.Any) -> T.Any:  #28 (line in Coconut source)
        """
    mapMaybe :: Filterable f => (a -> Maybe b) -> f a -> f b
    -- keeps the type of container, unlike Data.Maybe's
    """  #28 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #35 (line in Coconut source)
        _coconut_case_xs_0 = xs  #34 (line in Coconut source)
        if (defines)(_coconut_case_xs_0, "__mapMaybe__"):  #34 (line in Coconut source)
            return method(_coconut_case_xs_0, "__mapMaybe__")(func)  #34 (line in Coconut source)
        if _coconut.isinstance(xs, Just):  #35 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #35 (line in Coconut source)
            return func(_coconut_case_x_0)  #35 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Maybe, _coconut.typing.cast(Maybe, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #36 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_0):  #36 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_sentinel  #36 (line in Coconut source)
            return _coconut_case_xs_1  #36 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #37 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_1):  #37 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_sentinel  #37 (line in Coconut source)
            found = (starmap)(lambda key, x: (key, func(x)), _coconut_case_xs_2.items())  #38 (line in Coconut source)
            return rebuild(_coconut_case_xs_2, {key: m.x for key, m in found if (isinstance)(m, Just)})  #39 (line in Coconut source)
        _coconut_case_xs_3 = _coconut_sentinel  #40 (line in Coconut source)
        return rebuild(  #40 (line in Coconut source)
            _coconut_case_xs_3, (m.x for m in map(func, toList(_coconut_case_xs_3)) if (isinstance)(m, Just)))  #41 (line in Coconut source)


else:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    @_coconut_match_params('0 func, xs', {"func": '_coconut.typing.Callable[[T.Any], Maybe[T.Any]]', "xs": 'T.Any', "return": 'T.Any'})  #28 (line in Coconut source)
    def mapMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #28 (line in Coconut source)
        """
    mapMaybe :: Filterable f => (a -> Maybe b) -> f a -> f b
    -- keeps the type of container, unlike Data.Maybe's
    """  #28 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #28 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #28 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #28 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #28 (line in Coconut source)
        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #34 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #34 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #34 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_1  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                func = _coconut_match_set_name_func  #34 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #34 (line in Coconut source)
                if (defines)(xs, "__mapMaybe__"):  #34 (line in Coconut source)

                    return _coconut_tail_call_of(method(xs, "__mapMaybe__"))(func)  #34 (line in Coconut source)
                else:  #34 (line in Coconut source)
                    _coconut_match_check_0 = False  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #35 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #35 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #35 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #35 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #35 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #35 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #35 (line in Coconut source)
                        _coconut_match_check_0 = None  #35 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                func = _coconut_match_set_name_func  #35 (line in Coconut source)
                x = _coconut_match_set_name_x  #35 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #36 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, Maybe):  #36 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_4  #36 (line in Coconut source)
                    if not _coconut_match_kwargs:  #36 (line in Coconut source)
                        _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #36 (line in Coconut source)

                return xs  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #37 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #37 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #37 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, _Mapping):  #37 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_6  #37 (line in Coconut source)
                    if not _coconut_match_kwargs:  #37 (line in Coconut source)
                        _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                func = _coconut_match_set_name_func  #37 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #37 (line in Coconut source)

                found = (starmap)(lambda key, x: (key, func(x)), xs.items())  #38 (line in Coconut source)
                return _coconut_tail_call_of(rebuild)(xs, {key: m.x for key, m in found if (isinstance)(m, Just)})  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #40 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #40 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7  #40 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_8  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                func = _coconut_match_set_name_func  #40 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #40 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(  #40 (line in Coconut source)
                    xs, (m.x for m in map(func, toList(xs)) if (isinstance)(m, Just)))  #41 (line in Coconut source)



        if not _coconut_match_check_0:  #28 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapMaybe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #28 (line in Coconut source)




@_coconut_tco  #45 (line in Coconut source)
def catMaybes(xs: T.Any) -> T.Any:  #45 (line in Coconut source)
    """
    catMaybes :: Filterable f => f (Maybe a) -> f a
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(ident, xs)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catMaybes)  #45 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[T.Any], bool], xs: T.Any) -> T.Any:  #52 (line in Coconut source)
    """
    filter :: Filterable f => (a -> Bool) -> f a -> f a
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(lambda x: Just(x) if pred(x) else nothing, xs)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #52 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def drain(xs: T.Any) -> T.Any:  #59 (line in Coconut source)
    """
    drain :: Filterable f => f a -> f b
    -- xs without any elements
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(const(nothing), xs)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drain)  #59 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _withered(traversing: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #67 (line in Coconut source)
    if (_coconut.isinstance)(xs, (str, bytes)):  #70 (line in Coconut source)
        # (a str can't hold the Maybes that the results are made of)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(catMaybes, (_coconut_partial(rebuild, xs), 0, False)), traversing(list(xs)))  #69 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(catMaybes, traversing(xs))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_withered)  #67 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def wither(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #75 (line in Coconut source)
    """
    wither :: (Witherable t, Applicative f) => (a -> f (Maybe b)) -> t a -> f (t b)
    -- traverse, but leaving out the elements that func gives Nothing for
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(_withered)(_coconut_partial(traverse, func), xs)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wither)  #75 (line in Coconut source)


witherM = wither  #83 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def forMaybe(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #86 (line in Coconut source)
    """
    forMaybe :: (Witherable t, Applicative f) => t a -> (a -> f (Maybe b)) -> f (t b)
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(wither)(func, xs)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forMaybe)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def filterA(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #93 (line in Coconut source)
    """
    filterA :: (Witherable t, Applicative f) => (a -> f Bool) -> t a -> f (t a)
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(wither)(lambda x: (fmap)(lambda ok: Just(x) if ok else nothing, pred(x)), xs)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterA)  #93 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def witherMap(done: _coconut.typing.Callable[[T.Any], T.Any], func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #100 (line in Coconut source)
    """
    witherMap :: (Witherable t, Applicative m) => (t b -> r) -> (a -> m (Maybe b)) -> t a -> m r
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(done, wither(func, xs))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(witherMap)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def ordNubOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #107 (line in Coconut source)
    """
    ordNubOn :: (Witherable t, Ord b) => (a -> b) -> t a -> t a
    -- keeps the first element with each key
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(rebuild)(xs, (map)(_coconut.operator.itemgetter((0)), collectby(key, toList(xs)).values()))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ordNubOn)  #107 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def ordNub(xs: T.Any) -> T.Any:  #115 (line in Coconut source)
    """
    ordNub :: (Witherable t, Ord a) => t a -> t a
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(ordNubOn)(ident, xs)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ordNub)  #115 (line in Coconut source)


hashNub = ordNub  #122 (line in Coconut source)
hashNubOn = ordNubOn  #123 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def iwither(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #126 (line in Coconut source)
    """
    iwither :: (WitherableWithIndex i t, Applicative f) => (i -> a -> f (Maybe b)) -> t a -> f (t b)
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(_withered)(_coconut_partial(itraverse, func), xs)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iwither)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def ifilterA(pred: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #133 (line in Coconut source)
    """
    ifilterA :: (WitherableWithIndex i t, Applicative f) => (i -> a -> f Bool) -> t a -> f (t a)
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(iwither)(lambda i, x: (fmap)(lambda ok: Just(x) if ok else nothing, pred(i, x)), xs)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifilterA)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def imapMaybe(func: _coconut.typing.Callable[[T.Any, T.Any], Maybe[T.Any]], xs: T.Any) -> T.Any:  #140 (line in Coconut source)
    """
    imapMaybe :: FilterableWithIndex i t => (i -> a -> Maybe b) -> t a -> t b
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of((runIdentity))(iwither(_coconut_base_compose(func, (Identity, 0, False)), xs))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapMaybe)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def ifilter(pred: _coconut.typing.Callable[[T.Any, T.Any], bool], xs: T.Any) -> T.Any:  #147 (line in Coconut source)
    """
    ifilter :: FilterableWithIndex i t => (i -> a -> Bool) -> t a -> t a
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(imapMaybe)(lambda i, x: Just(x) if pred(i, x) else nothing, xs)  #151 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifilter)  #147 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _coconut_op_U3c_U24_U3f_U3e(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], xs: T.Any) -> T.Any:  #158 (line in Coconut source)
    """
    (<$?>) = mapMaybe
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(func, xs)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U24_U3f_U3e)  #158 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _coconut_op_U3c_U26_U3f_U3e(xs: T.Any, func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]]) -> T.Any:  #165 (line in Coconut source)
    """
    (<&?>) = flip mapMaybe
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(func, xs)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U26_U3f_U3e)  #165 (line in Coconut source)


__all__ = [  #172 (line in Coconut source)
    "Filterable",  #173 (line in Coconut source)
    "mapMaybe",  #174 (line in Coconut source)
    "catMaybes",  #175 (line in Coconut source)
    "filter",  #176 (line in Coconut source)
    "drain",  #177 (line in Coconut source)
    "wither",  #178 (line in Coconut source)
    "witherM",  #179 (line in Coconut source)
    "forMaybe",  #180 (line in Coconut source)
    "filterA",  #181 (line in Coconut source)
    "witherMap",  #182 (line in Coconut source)
    "ordNubOn",  #183 (line in Coconut source)
    "ordNub",  #184 (line in Coconut source)
    "hashNub",  #185 (line in Coconut source)
    "hashNubOn",  #186 (line in Coconut source)
    "iwither",  #187 (line in Coconut source)
    "ifilterA",  #188 (line in Coconut source)
    "imapMaybe",  #189 (line in Coconut source)
    "ifilter", "_coconut_op_U3c_U24_U3f_U3e", "_coconut_op_U3c_U26_U3f_U3e"]  #190 (line in Coconut source)
