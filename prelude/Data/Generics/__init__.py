#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfbb3864e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Generics/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Generics: generic traversals of whole structures (the syb package's
"Scrap your boilerplate" combinators, built on Data.Data).

A traversal applies a function at every level of a structure, and mkT, mkQ,
and mkM turn a function on one type, which its parameter's annotation gives,
into one that works at any type, by leaving the others alone:

    raise_ = mkT(def (Salary(s)) -> Salary => Salary(s * 1.1))
    everywhere(mkT(def (n: int) => n + 1), [Just(1), nothing]) == [Just(2), nothing]
    everything((+), mkQ(0, def (n: int) => n), (1, [2, Just(3)])) == 6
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)
import inspect as _inspect  #15 (line in Coconut source)

from prelude.base.classes import bind  #17 (line in Coconut source)
from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Data.Data import gmapT  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Data import gmapQ  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Data import gmapM  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Data import gmapQl  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Data import gmapQr  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Data import gmapQi  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Data import glength  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Data import toConstr  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Data import showConstr  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Data import cast  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Data import _children  # NOQA (re-exported)  #19 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def _annotated_type(func: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #34 (line in Coconut source)
    """The type that func's (first) parameter is annotated with, or T.Any."""  #35 (line in Coconut source)
    try:  #36 (line in Coconut source)
        params = tuple(_inspect.signature(func).parameters)  #37 (line in Coconut source)
        hints = T.get_type_hints(func)  #38 (line in Coconut source)
    except (TypeError, ValueError, NameError):  #39 (line in Coconut source)
        return T.Any  #40 (line in Coconut source)
    if params:  #41 (line in Coconut source)
        return _coconut_tail_call_of(hints.get)(params[0], T.Any)  #41 (line in Coconut source)
    return T.Any  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_annotated_type)  #34 (line in Coconut source)


def _applies(func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[[T.Any], bool]:  #44 (line in Coconut source)
    """Whether a value has the type that func takes (a Bool isn't an Int, unlike in Python)."""  #45 (line in Coconut source)
    _coconut_where_tp_0 = _annotated_type(func)  #47 (line in Coconut source)


    # Extending functions to every type:


    return lambda x: (isinstance)(cast(_coconut_where_tp_0, x), Just)  #46 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applies)  #44 (line in Coconut source)


def extT(default: _coconut.typing.Callable[[T.Any], T.Any], func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #53 (line in Coconut source)
    """
    extT :: (Typeable a, Typeable b) => (a -> a) -> (b -> b) -> a -> a
    -- func for the values of the type that it takes, and default for the rest
    """  #57 (line in Coconut source)
    _coconut_where_applies_0 = _applies(func)  #59 (line in Coconut source)


    return lambda x: func(x) if _coconut_where_applies_0(x) else default(x)  #58 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(extT)  #53 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def mkT(func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #62 (line in Coconut source)
    """
    mkT :: (Typeable a, Typeable b) => (b -> b) -> a -> a
    -- a transformation: func for values of the type that it takes, and the
    --  identity for the rest
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(extT)(ident, func)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkT)  #62 (line in Coconut source)


extQ = extT  #71 (line in Coconut source)
extM = extT  #72 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def mkQ(default: _coconut_typevar_R_0, func: _coconut.typing.Callable[..., _coconut_typevar_R_0]) -> _coconut.typing.Callable[[T.Any], _coconut_typevar_R_0]:  #75 (line in Coconut source)
    """
    mkQ :: (Typeable a, Typeable b) => r -> (b -> r) -> a -> r
    -- a query: func for values of the type that it takes, and default for
    --  the rest
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(extT)(const(default), func)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkQ)  #75 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def mkM(func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #84 (line in Coconut source)
    """
    mkM :: (Monad m, Typeable a, Typeable b) => (b -> m b) -> a -> m a
    -- a monadic transformation: func for values of the type that it takes,
    --  and pure for the rest
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(extT)(pure, func)  #90 (line in Coconut source)


# Transformations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkM)  #84 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def everywhere(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #96 (line in Coconut source)
    """
    everywhere :: (forall a. Data a => a -> a) -> (forall a. Data a => a -> a)
    -- applies func everywhere in x, from the bottom up
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(func)(gmapT(_coconut_partial(everywhere, func), x))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(everywhere)  #96 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def everywhere_(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #104 (line in Coconut source)
    """
    everywhere' :: (forall a. Data a => a -> a) -> (forall a. Data a => a -> a)
    -- applies func everywhere in x, from the top down (including inside
    --  what it returns)
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(gmapT)(_coconut_partial(everywhere_, func), func(x))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(everywhere_)  #104 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def everywhereBut(stop: _coconut.typing.Callable[[T.Any], bool], func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #113 (line in Coconut source)
    """
    everywhereBut :: GenericQ Bool -> GenericT -> GenericT
    -- everywhere, except at and inside anything for which stop is True
    """  #117 (line in Coconut source)
    if stop(x):  #118 (line in Coconut source)
        return x  #118 (line in Coconut source)
    return _coconut_tail_call_of(func)(gmapT(_coconut_partial(everywhereBut, stop, func), x))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(everywhereBut)  #113 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def everywhereM(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #121 (line in Coconut source)
    """
    everywhereM :: Monad m => GenericM m -> GenericM m
    -- everywhere with effects, from the bottom up
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of((bind))(gmapM(_coconut_partial(everywhereM, func), x), func)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(everywhereM)  #121 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def somewhere(func: _coconut.typing.Callable[[T.Any], Maybe], x: T.Any) -> Maybe:  #129 (line in Coconut source)
    """
    somewhere :: MonadPlus m => GenericM m -> GenericM m  -- at m = Maybe
    -- applies func at the topmost places where it succeeds, and is Nothing
    --  if there are none
    """  #134 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #135 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        if TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_match_set_name_changed = _coconut_sentinel  #135 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #135 (line in Coconut source)
            changed = _coconut_sentinel  #135 (line in Coconut source)
            y = _coconut_sentinel  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((changed, y))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #135 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((changed, y))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
        _coconut_match_set_name_changed = _coconut_match_temp_0[0]  #135 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_0[1]  #135 (line in Coconut source)
        if _coconut_match_kwargs:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((changed, y))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
        changed = _coconut_match_set_name_changed  #135 (line in Coconut source)
        y = _coconut_match_set_name_y  #135 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #135 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((changed, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)
        if changed:  #135 (line in Coconut source)
            return _coconut_tail_call_of(Just)(y)  #135 (line in Coconut source)
        return nothing  #135 (line in Coconut source)

    return _coconut_tail_call_of(((_coconut_lambda_0)))(_somewhere(func, x))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(somewhere)  #129 (line in Coconut source)


def _somewhere(func: _coconut.typing.Callable[[T.Any], Maybe], x: T.Any) -> (_coconut.typing.Tuple[bool, T.Any]):  #138 (line in Coconut source)
    """Whether func succeeded anywhere in x, and the result."""  #139 (line in Coconut source)
    _coconut_where_changes_and_results_0 = [_somewhere(func, child) for child in _children(x)]  #145 (line in Coconut source)
    _coconut_where_changes_0 = [changed for changed, _ in _coconut_where_changes_and_results_0]  #146 (line in Coconut source)
    _coconut_where_results_0 = [y for _, y in _coconut_where_changes_and_results_0]  #147 (line in Coconut source)


    return (  #140 (line in Coconut source)
        (True, result.x)  #141 (line in Coconut source)
        if (isinstance)((result := func(x)), Just)  #142 (line in Coconut source)
        else (any(_coconut_where_changes_0), _refill(x, _coconut_where_results_0)))  #143 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_somewhere)  #138 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _refill(x: T.Any, children: T.List[T.Any]) -> T.Any:  #150 (line in Coconut source)
    """x with the given children."""  #151 (line in Coconut source)
    _coconut_where_left_0 = iter(children)  #153 (line in Coconut source)


    # Queries:


    return _coconut_tail_call_of(gmapT)(lambda _: next(_coconut_where_left_0), x)  #152 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refill)  #150 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def everything(op: _coconut.typing.Callable[[_coconut_typevar_R_1, _coconut_typevar_R_1], _coconut_typevar_R_1], query: _coconut.typing.Callable[[T.Any], _coconut_typevar_R_1], x: T.Any) -> _coconut_typevar_R_1:  #159 (line in Coconut source)
    """
    everything :: (r -> r -> r) -> GenericQ r -> GenericQ r
    -- combines the results of query on x and on everything inside it, from
    --  the top down and left to right
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(gmapQl)(op, query(x), _coconut_partial(everything, op, query), x)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(everything)  #159 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #168 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def everythingBut(op: _coconut.typing.Callable[[_coconut_typevar_R_2, _coconut_typevar_R_2], _coconut_typevar_R_2], query: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[_coconut_typevar_R_2, bool])], x: T.Any) -> _coconut_typevar_R_2:  #168 (line in Coconut source)
    """
    everythingBut :: (r -> r -> r) -> GenericQ (r, Bool) -> GenericQ r
    -- everything, where query also says whether to stop there rather than
    --  going further inside
    """  #173 (line in Coconut source)
    _coconut_where_result_0, _coconut_where_stop_0 = query(x)  #175 (line in Coconut source)


    if _coconut_where_stop_0:  #174 (line in Coconut source)
        return _coconut_where_result_0  #174 (line in Coconut source)
    return _coconut_tail_call_of(gmapQl)(op, _coconut_where_result_0, _coconut_partial(everythingBut, op, query), x)  #174 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(everythingBut)  #168 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def listify(pred: _coconut.typing.Callable[..., bool], x: T.Any) -> T.List[T.Any]:  #178 (line in Coconut source)
    """
    listify :: Typeable r => (r -> Bool) -> GenericQ [r]
    -- everything in x of the type that pred takes for which it's True
    """  #182 (line in Coconut source)
    _coconut_where_applies_1 = _applies(pred)  #184 (line in Coconut source)


    return _coconut_tail_call_of(everything)((_coconut.operator.add), extT(lambda _: [], lambda y: [y,] if _coconut_where_applies_1(y) and pred(y) else []), x)  #183 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(listify)  #178 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def something(query: _coconut.typing.Callable[[T.Any], Maybe], x: T.Any) -> Maybe:  #187 (line in Coconut source)
    """
    something :: GenericQ (Maybe u) -> GenericQ (Maybe u)
    -- the first Just that query gives, from the top down and left to right
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: r if (isinstance)(r, Just) else _first(query, _children(x)))))(query(x))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(something)  #187 (line in Coconut source)


def _first(query: _coconut.typing.Callable[[T.Any], Maybe], xs: _coconut.typing.Iterable[T.Any]) -> Maybe:  #195 (line in Coconut source)
    return next(  #196 (line in Coconut source)
        (r for r in (something(query, child) for child in xs) if (isinstance)(r, Just)),  #197 (line in Coconut source)
        nothing)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #195 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #202 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def synthesize(init: _coconut_typevar_S_0, op: _coconut.typing.Callable[[_coconut_typevar_R_3, _coconut_typevar_S_0], _coconut_typevar_S_0], func: _coconut.typing.Callable[[T.Any, _coconut_typevar_S_0], _coconut_typevar_R_3], x: T.Any) -> _coconut_typevar_R_3:  #202 (line in Coconut source)
    """
    synthesize :: s -> (t -> s -> s) -> GenericQ (s -> t) -> GenericQ t
    -- computes a value for each node from those of its children, combined
    --  with op
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, gmapQr(op, init, _coconut_partial(synthesize, init, op, func), x))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(synthesize)  #202 (line in Coconut source)


def gsize(x: T.Any) -> int:  #211 (line in Coconut source)
    """
    gsize :: Data a => a -> Int
    -- the number of nodes in x
    """  #215 (line in Coconut source)
    return 1 + sum(gmapQ(gsize, x))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gsize)  #211 (line in Coconut source)


def gdepth(x: T.Any) -> int:  #219 (line in Coconut source)
    """
    gdepth :: GenericQ Int
    """  #222 (line in Coconut source)
    return 1 + max(gmapQ(gdepth, x), default=0)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gdepth)  #219 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def gcount(pred: _coconut.typing.Callable[[T.Any], bool], x: T.Any) -> int:  #226 (line in Coconut source)
    """
    gcount :: GenericQ Bool -> GenericQ Int
    -- how many nodes in x satisfy pred
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(everything)((_coconut.operator.add), _coconut_base_compose(pred, (int, 0, False)), x)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gcount)  #226 (line in Coconut source)


def gshow(x: T.Any) -> str:  #234 (line in Coconut source)
    """
    gshow :: Data a => a -> String
    -- x's constructors in prefix form, all parenthesized
    """  #238 (line in Coconut source)
    return "(" + " ".join([showConstr(toConstr(x)),] + gmapQ(gshow, x)) + ")"  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gshow)  #234 (line in Coconut source)


def geq(x: T.Any, y: T.Any) -> bool:  #242 (line in Coconut source)
    """
    geq :: Data a => a -> a -> Bool
    -- generic equality: the same constructors all the way down
    """  #246 (line in Coconut source)
    return toConstr(x) == toConstr(y) and glength(x) == glength(y) and all(  #247 (line in Coconut source)
        (geq(a, b) for a, b in zip(gmapQ(ident, x), gmapQ(ident, y))))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geq)  #242 (line in Coconut source)


__all__ = [  #252 (line in Coconut source)
    "extT",  #253 (line in Coconut source)
    "extQ",  #254 (line in Coconut source)
    "extM",  #255 (line in Coconut source)
    "mkT",  #256 (line in Coconut source)
    "mkQ",  #257 (line in Coconut source)
    "mkM",  #258 (line in Coconut source)
    "everywhere",  #259 (line in Coconut source)
    "everywhere_",  #260 (line in Coconut source)
    "everywhereBut",  #261 (line in Coconut source)
    "everywhereM",  #262 (line in Coconut source)
    "somewhere",  #263 (line in Coconut source)
    "everything",  #264 (line in Coconut source)
    "everythingBut",  #265 (line in Coconut source)
    "listify",  #266 (line in Coconut source)
    "something",  #267 (line in Coconut source)
    "synthesize",  #268 (line in Coconut source)
    "gsize",  #269 (line in Coconut source)
    "gdepth",  #270 (line in Coconut source)
    "gcount",  #271 (line in Coconut source)
    "gshow",  #272 (line in Coconut source)
    "geq",  #273 (line in Coconut source)
    "gmapT",  #274 (line in Coconut source)
    "gmapQ",  #275 (line in Coconut source)
    "gmapM",  #276 (line in Coconut source)
    "gmapQl",  #277 (line in Coconut source)
    "gmapQr",  #278 (line in Coconut source)
    "gmapQi",  #279 (line in Coconut source)
    "glength",  #280 (line in Coconut source)
    "toConstr",  #281 (line in Coconut source)
    "showConstr"]  #282 (line in Coconut source)
