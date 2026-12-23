#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x211019b6

# Compiled with Coconut version 3.4.0-post_dev34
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)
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



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #25 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    def mapMaybe(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], xs: T.Any) -> T.Any:  #28 (line in Coconut source)
        """
    mapMaybe :: Filterable f => (a -> Maybe b) -> f a -> f b
    -- keeps the type of container, unlike Data.Maybe's
    """  #28 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    @_coconut_match_params('0 func, xs', {"func": '_coconut.typing.Callable[[T.Any], Maybe[T.Any]]', "xs": 'T.Any', "return": 'T.Any'})  #32 (line in Coconut source)
    def mapMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #28 (line in Coconut source)
        """
    mapMaybe :: Filterable f => (a -> Maybe b) -> f a -> f b
    -- keeps the type of container, unlike Data.Maybe's
    """  #28 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #28 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #28 (line in Coconut source)

        if TYPE_CHECKING:  #28 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #28 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #28 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #28 (line in Coconut source)
        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #34 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #34 (line in Coconut source)
                func = _coconut_sentinel  #34 (line in Coconut source)
                xs = _coconut_sentinel  #34 (line in Coconut source)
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
            if TYPE_CHECKING:  #35 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #35 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #35 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #35 (line in Coconut source)
                func = _coconut_sentinel  #35 (line in Coconut source)
                x = _coconut_sentinel  #35 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #35 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #35 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #35 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Just):  #35 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #35 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #35 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                func = _coconut_match_set_name_func  #35 (line in Coconut source)
                x = _coconut_match_set_name_x  #35 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
            if TYPE_CHECKING:  #36 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #36 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #36 (line in Coconut source)
                xs = _coconut_sentinel  #36 (line in Coconut source)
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
            if TYPE_CHECKING:  #37 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #37 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #37 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #37 (line in Coconut source)
                func = _coconut_sentinel  #37 (line in Coconut source)
                xs = _coconut_sentinel  #37 (line in Coconut source)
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
            if TYPE_CHECKING:  #40 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #40 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #40 (line in Coconut source)
                func = _coconut_sentinel  #40 (line in Coconut source)
                xs = _coconut_sentinel  #40 (line in Coconut source)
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

                return _coconut_tail_call_of(rebuild)(xs, (m.x for m in map(func, toList(xs)) if (isinstance)(m, Just)))  #40 (line in Coconut source)



        if _coconut_match_check_0 is False:  #28 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapMaybe:', _coconut_match_args, _coconut_match_kwargs)  #28 (line in Coconut source)




@_coconut_tco  #43 (line in Coconut source)
def catMaybes(xs: T.Any) -> T.Any:  #43 (line in Coconut source)
    """
    catMaybes :: Filterable f => f (Maybe a) -> f a
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(ident, xs)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catMaybes)  #43 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[T.Any], bool], xs: T.Any) -> T.Any:  #50 (line in Coconut source)
    """
    filter :: Filterable f => (a -> Bool) -> f a -> f a
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(lambda x: Just(x) if pred(x) else nothing, xs)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #50 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def drain(xs: T.Any) -> T.Any:  #57 (line in Coconut source)
    """
    drain :: Filterable f => f a -> f b
    -- xs without any elements
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(const(nothing), xs)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drain)  #57 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _withered(traversing: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #65 (line in Coconut source)
    if (isinstance)(xs, (str, bytes)):  #67 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(catMaybes, (_coconut_partial(rebuild, xs), 0, False)), traversing(list(xs)))  #67 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(catMaybes, traversing(xs))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_withered)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def wither(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #72 (line in Coconut source)
    """
    wither :: (Witherable t, Applicative f) => (a -> f (Maybe b)) -> t a -> f (t b)
    -- traverse, but leaving out the elements that func gives Nothing for
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(_withered)(_coconut_partial(traverse, func), xs)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wither)  #72 (line in Coconut source)


witherM = wither  #80 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def forMaybe(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #83 (line in Coconut source)
    """
    forMaybe :: (Witherable t, Applicative f) => t a -> (a -> f (Maybe b)) -> f (t b)
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(wither)(func, xs)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forMaybe)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def filterA(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #90 (line in Coconut source)
    """
    filterA :: (Witherable t, Applicative f) => (a -> f Bool) -> t a -> f (t a)
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(wither)(lambda x: (fmap)(lambda ok: Just(x) if ok else nothing, pred(x)), xs)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterA)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def witherMap(done: _coconut.typing.Callable[[T.Any], T.Any], func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #97 (line in Coconut source)
    """
    witherMap :: (Witherable t, Applicative m) => (t b -> r) -> (a -> m (Maybe b)) -> t a -> m r
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(done, wither(func, xs))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(witherMap)  #97 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def ordNubOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #104 (line in Coconut source)
    """
    ordNubOn :: (Witherable t, Ord b) => (a -> b) -> t a -> t a
    -- keeps the first element with each key
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(rebuild)(xs, (map)(_coconut.operator.itemgetter((0)), collectby(key, toList(xs)).values()))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ordNubOn)  #104 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def ordNub(xs: T.Any) -> T.Any:  #112 (line in Coconut source)
    """
    ordNub :: (Witherable t, Ord a) => t a -> t a
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(ordNubOn)(ident, xs)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ordNub)  #112 (line in Coconut source)


hashNub = ordNub  #119 (line in Coconut source)
hashNubOn = ordNubOn  #120 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def iwither(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #123 (line in Coconut source)
    """
    iwither :: (WitherableWithIndex i t, Applicative f) => (i -> a -> f (Maybe b)) -> t a -> f (t b)
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(_withered)(_coconut_partial(itraverse, func), xs)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iwither)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def ifilterA(pred: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #130 (line in Coconut source)
    """
    ifilterA :: (WitherableWithIndex i t, Applicative f) => (i -> a -> f Bool) -> t a -> f (t a)
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(iwither)(lambda i, x: (fmap)(lambda ok: Just(x) if ok else nothing, pred(i, x)), xs)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifilterA)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def imapMaybe(func: _coconut.typing.Callable[[T.Any, T.Any], Maybe[T.Any]], xs: T.Any) -> T.Any:  #137 (line in Coconut source)
    """
    imapMaybe :: FilterableWithIndex i t => (i -> a -> Maybe b) -> t a -> t b
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of((runIdentity))(iwither(_coconut_base_compose(func, (Identity, 0, False)), xs))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapMaybe)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def ifilter(pred: _coconut.typing.Callable[[T.Any, T.Any], bool], xs: T.Any) -> T.Any:  #144 (line in Coconut source)
    """
    ifilter :: FilterableWithIndex i t => (i -> a -> Bool) -> t a -> t a
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(imapMaybe)(lambda i, x: Just(x) if pred(i, x) else nothing, xs)  #148 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifilter)  #144 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def _coconut_op_U3c_U24_U3f_U3e(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], xs: T.Any) -> T.Any:  #155 (line in Coconut source)
    """
    (<$?>) = mapMaybe
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(func, xs)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U24_U3f_U3e)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _coconut_op_U3c_U26_U3f_U3e(xs: T.Any, func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]]) -> T.Any:  #162 (line in Coconut source)
    """
    (<&?>) = flip mapMaybe
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(func, xs)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U26_U3f_U3e)  #162 (line in Coconut source)


__all__ = [  #169 (line in Coconut source)
    "Filterable",  #170 (line in Coconut source)
    "mapMaybe",  #171 (line in Coconut source)
    "catMaybes",  #172 (line in Coconut source)
    "filter",  #173 (line in Coconut source)
    "drain",  #174 (line in Coconut source)
    "wither",  #175 (line in Coconut source)
    "witherM",  #176 (line in Coconut source)
    "forMaybe",  #177 (line in Coconut source)
    "filterA",  #178 (line in Coconut source)
    "witherMap",  #179 (line in Coconut source)
    "ordNubOn",  #180 (line in Coconut source)
    "ordNub",  #181 (line in Coconut source)
    "hashNub",  #182 (line in Coconut source)
    "hashNubOn",  #183 (line in Coconut source)
    "iwither",  #184 (line in Coconut source)
    "ifilterA",  #185 (line in Coconut source)
    "imapMaybe",  #186 (line in Coconut source)
    "ifilter", "_coconut_op_U3c_U24_U3f_U3e", "_coconut_op_U3c_U26_U3f_U3e"]  #187 (line in Coconut source)
