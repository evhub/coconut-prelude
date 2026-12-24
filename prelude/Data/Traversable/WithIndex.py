#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x410caad7

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../prelude-source/Data/Traversable/WithIndex.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Traversable.WithIndex: traversals that also give each element's index
(the indexed-traversable package).

    itraverse((i, x) => print_(f"{i}: {x}"), ["a", "b"])
    itraverse((key, val) => check(key, val), {"a": 1})

The index of an element is its position in a list (or any other
Traversable), its key in a mapping, its index in an Array, its path of
positions from the root in a Tree, and () in a Maybe. A type of your own
can choose another by defining __itraverse__(self, func).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #15 (line in Coconut source)

from prelude.base.instances import defines  #17 (line in Coconut source)
from prelude.base.instances import method  #17 (line in Coconut source)
from prelude.base.instances import instance  #17 (line in Coconut source)
from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.classes import liftA2  #18 (line in Coconut source)
from prelude.base.classes import rebuild  #18 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.base.foldable import traverse  #20 (line in Coconut source)
from prelude.base.foldable import toList  #20 (line in Coconut source)
from prelude.Control.Applicative.Backwards import Backwards  #21 (line in Coconut source)
from prelude.Control.Applicative.Backwards import forwards  #21 (line in Coconut source)
from prelude.Control.Monad.State import state  #22 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #22 (line in Coconut source)
from prelude.Control.Monad.State import runState  #22 (line in Coconut source)
from prelude.Data.Array import Array  #23 (line in Coconut source)
from prelude.Data.Array import array  #23 (line in Coconut source)
from prelude.Data.Array import assocs  #23 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #24 (line in Coconut source)
from prelude.Data.Tree import Node  #25 (line in Coconut source)


class TraversableWithIndex(T.Protocol):  #28 (line in Coconut source)
    """
    class (FunctorWithIndex i t, FoldableWithIndex i t, Traversable t) => TraversableWithIndex i t where
        itraverse :: Applicative f => (i -> a -> f b) -> t a -> f (t b)
    """  #32 (line in Coconut source)
    def __itraverse__(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], /) -> T.Any:  #33 (line in Coconut source)
        ...  #33 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #33 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #33 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def _numbered(t: T.Any) -> T.Any:  #36 (line in Coconut source)
    """t with each element x replaced by (i, x)."""  #37 (line in Coconut source)
    return _coconut_tail_call_of(evalState)(traverse(lambda x: state(lambda i: ((i, x), i + 1)), t), 0)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbered)  #36 (line in Coconut source)


if TYPE_CHECKING:  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def itraverse(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], t: T.Any) -> T.Any:  #41 (line in Coconut source)
        """
    itraverse :: (TraversableWithIndex i t, Applicative f) => (i -> a -> f b) -> t a -> f (t b)
    """  #41 (line in Coconut source)

        _coconut_case_t_0 = t  #46 (line in Coconut source)
        if (defines)(_coconut_case_t_0, "__itraverse__"):  #46 (line in Coconut source)
            return method(_coconut_case_t_0, "__itraverse__")(func)  #46 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #47 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_0):  #47 (line in Coconut source)
            _coconut_case_t_1 = _coconut_sentinel  #47 (line in Coconut source)
            keys = tuple(_coconut_case_t_1)  #48 (line in Coconut source)
            return (fmap)(  #49 (line in Coconut source)
                lambda vals: rebuild(_coconut_case_t_1, zip(keys, vals)),  #50 (line in Coconut source)
                traverse(lambda key: func(key, _coconut_case_t_1[key]), keys))  #49 (line in Coconut source)
        _coconut_case_t_2 = _coconut_sentinel  #52 (line in Coconut source)
        if (defines)(_coconut_case_t_2, "__traverse__"):  #52 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #53 (line in Coconut source)
            else:  #53 (line in Coconut source)
                @_coconut_tco  #53 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #53 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
                    _coconut_match_check_0 = False  #53 (line in Coconut source)
                    if TYPE_CHECKING:  #53 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_sentinel  #53 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #53 (line in Coconut source)
                        i = _coconut_sentinel  #53 (line in Coconut source)
                        x = _coconut_sentinel  #53 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #53 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #53 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_temp_0[0]  #53 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[1]  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_0 = True  #53 (line in Coconut source)
                    if _coconut_match_check_0:  #53 (line in Coconut source)
                        i = _coconut_match_set_name_i  #53 (line in Coconut source)
                        x = _coconut_match_set_name_x  #53 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #53 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, t if t `defines` "__traverse__") = traverse((def ((i, x)) => func(i, x)), _numbered(t))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #53 (line in Coconut source)
                    if _coconut_match_check_0 is False:  #53 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case(func, t if t `defines` "__traverse__") = traverse((def ((i, x)) => func(i, x)), _numbered(t))', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)
                    return _coconut_tail_call_of(func)(i, x)  #53 (line in Coconut source)

            return traverse((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _numbered(_coconut_case_t_2))  #52 (line in Coconut source)
        _coconut_case_t_3 = _coconut_sentinel  #53 (line in Coconut source)
        if TYPE_CHECKING:  #54 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #54 (line in Coconut source)
        else:  #54 (line in Coconut source)
            @_coconut_tco  #54 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #54 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
                _coconut_match_check_1 = False  #54 (line in Coconut source)
                if TYPE_CHECKING:  #54 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #54 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #54 (line in Coconut source)
                    i = _coconut_sentinel  #54 (line in Coconut source)
                    x = _coconut_sentinel  #54 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
                if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #54 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #54 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_1[0]  #54 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[1]  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_1 = True  #54 (line in Coconut source)
                if _coconut_match_check_1:  #54 (line in Coconut source)
                    i = _coconut_match_set_name_i  #54 (line in Coconut source)
                    x = _coconut_match_set_name_x  #54 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #54 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, t) = traverse((def ((i, x)) => func(i, x)), list(enumerate(toList(t)))) |> fmap$(rebuild$(t))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)
                if _coconut_match_check_1 is False:  #54 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case(func, t) = traverse((def ((i, x)) => func(i, x)), list(enumerate(toList(t)))) |> fmap$(rebuild$(t))', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
                return _coconut_tail_call_of(func)(i, x)  #54 (line in Coconut source)

        return (fmap)(_coconut_partial(rebuild, _coconut_case_t_3), traverse((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), list(enumerate(toList(_coconut_case_t_3)))))  #53 (line in Coconut source)


else:  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    @_coconut_match_params('0 func, t', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "t": 'T.Any', "return": 'T.Any'})  #44 (line in Coconut source)
    def itraverse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)
        """
    itraverse :: (TraversableWithIndex i t, Applicative f) => (i -> a -> f b) -> t a -> f (t b)
    """  #41 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #41 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #41 (line in Coconut source)
        if not _coconut_match_check_2:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #46 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #46 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2  #46 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_3  #46 (line in Coconut source)
                if not _coconut_match_kwargs:  #46 (line in Coconut source)
                    _coconut_match_check_2 = True  #46 (line in Coconut source)
            if _coconut_match_check_2:  #46 (line in Coconut source)
                func = _coconut_match_set_name_func  #46 (line in Coconut source)
                t = _coconut_match_set_name_t  #46 (line in Coconut source)
                if (defines)(t, "__itraverse__"):  #46 (line in Coconut source)

                    return _coconut_tail_call_of(method(t, "__itraverse__"))(func)  #46 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut_match_check_2 = False  #46 (line in Coconut source)

        if not _coconut_match_check_2:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #47 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #47 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_4  #47 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, _Mapping):  #47 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_5  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_2 = True  #47 (line in Coconut source)
            if _coconut_match_check_2:  #47 (line in Coconut source)
                func = _coconut_match_set_name_func  #47 (line in Coconut source)
                t = _coconut_match_set_name_t  #47 (line in Coconut source)

                keys = tuple(t)  #48 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(  #49 (line in Coconut source)
                    lambda vals: rebuild(t, zip(keys, vals)),  #50 (line in Coconut source)
                    traverse(lambda key: func(key, t[key]), keys))  #49 (line in Coconut source)

        if not _coconut_match_check_2:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #52 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #52 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6  #52 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_7  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_2 = True  #52 (line in Coconut source)
            if _coconut_match_check_2:  #52 (line in Coconut source)
                func = _coconut_match_set_name_func  #52 (line in Coconut source)
                t = _coconut_match_set_name_t  #52 (line in Coconut source)
                if (defines)(t, "__traverse__"):  #52 (line in Coconut source)

                    if TYPE_CHECKING:  #53 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #53 (line in Coconut source)
                    else:  #53 (line in Coconut source)
                        @_coconut_tco  #53 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #53 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
                            _coconut_match_check_0 = False  #53 (line in Coconut source)
                            if TYPE_CHECKING:  #53 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut_sentinel  #53 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #53 (line in Coconut source)
                                i = _coconut_sentinel  #53 (line in Coconut source)
                                x = _coconut_sentinel  #53 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                                _coconut_match_temp_0 = _coconut_match_args[0]  #53 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #53 (line in Coconut source)
                                    _coconut_match_set_name_i = _coconut_match_temp_0[0]  #53 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_0[1]  #53 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                        _coconut_match_check_0 = True  #53 (line in Coconut source)
                            if _coconut_match_check_0:  #53 (line in Coconut source)
                                i = _coconut_match_set_name_i  #53 (line in Coconut source)
                                x = _coconut_match_set_name_x  #53 (line in Coconut source)
                            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #53 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, t if t `defines` "__traverse__") = traverse((def ((i, x)) => func(i, x)), _numbered(t))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #53 (line in Coconut source)
                            if _coconut_match_check_0 is False:  #53 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(func, t if t `defines` "__traverse__") = traverse((def ((i, x)) => func(i, x)), _numbered(t))', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)
                            return _coconut_tail_call_of(func)(i, x)  #53 (line in Coconut source)

                    return _coconut_tail_call_of(traverse)((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _numbered(t))  #52 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut_match_check_2 = False  #52 (line in Coconut source)

        if not _coconut_match_check_2:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #53 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #53 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #53 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_9  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_2 = True  #53 (line in Coconut source)
            if _coconut_match_check_2:  #53 (line in Coconut source)
                func = _coconut_match_set_name_func  #53 (line in Coconut source)
                t = _coconut_match_set_name_t  #53 (line in Coconut source)

                if TYPE_CHECKING:  #54 (line in Coconut source)
                    _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #54 (line in Coconut source)
                else:  #54 (line in Coconut source)
                    @_coconut_tco  #54 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #54 (line in Coconut source)
                    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
                        _coconut_match_check_1 = False  #54 (line in Coconut source)
                        if TYPE_CHECKING:  #54 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_sentinel  #54 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #54 (line in Coconut source)
                            i = _coconut_sentinel  #54 (line in Coconut source)
                            x = _coconut_sentinel  #54 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_args[0]  #54 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #54 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut_match_temp_1[0]  #54 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_1[1]  #54 (line in Coconut source)
                                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                    _coconut_match_check_1 = True  #54 (line in Coconut source)
                        if _coconut_match_check_1:  #54 (line in Coconut source)
                            i = _coconut_match_set_name_i  #54 (line in Coconut source)
                            x = _coconut_match_set_name_x  #54 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #54 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, t) = traverse((def ((i, x)) => func(i, x)), list(enumerate(toList(t)))) |> fmap$(rebuild$(t))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)
                        if _coconut_match_check_1 is False:  #54 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(func, t) = traverse((def ((i, x)) => func(i, x)), list(enumerate(toList(t)))) |> fmap$(rebuild$(t))', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
                        return _coconut_tail_call_of(func)(i, x)  #54 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_partial(rebuild, t), traverse((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), list(enumerate(toList(t)))))  #53 (line in Coconut source)



        if _coconut_match_check_2 is False:  #41 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def itraverse:', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)




@_coconut_tco  #56 (line in Coconut source)
def ifor(t: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #56 (line in Coconut source)
    """
    ifor :: (TraversableWithIndex i t, Applicative f) => t a -> (i -> a -> f b) -> f (t b)
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(itraverse)(func, t)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifor)  #56 (line in Coconut source)


imapM = itraverse  #63 (line in Coconut source)
iforM = ifor  #64 (line in Coconut source)


def imapAccumL(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], init: T.Any, t: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #67 (line in Coconut source)
    """
    imapAccumL :: TraversableWithIndex i t => (i -> s -> a -> (s, b)) -> s -> t a -> (s, t b)
    """  #70 (line in Coconut source)
    _coconut_where_new_0, _coconut_where_acc_0 = runState(  #72 (line in Coconut source)
        itraverse(lambda i, x: state(lambda s: func(i, s, x)[::-1]), t), init)  #73 (line in Coconut source)


    return (_coconut_where_acc_0, _coconut_where_new_0)  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapAccumL)  #67 (line in Coconut source)


def imapAccumR(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], init: T.Any, t: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #77 (line in Coconut source)
    """
    imapAccumR :: TraversableWithIndex i t => (i -> s -> a -> (s, b)) -> s -> t a -> (s, t b)
    """  #80 (line in Coconut source)
    _coconut_where_new_1, _coconut_where_acc_1 = runState(  #82 (line in Coconut source)
        forwards(itraverse(lambda i, x: Backwards(state(lambda s: func(i, s, x)[::-1])), t)),  #83 (line in Coconut source)
        init)  #84 (line in Coconut source)


    return (_coconut_where_acc_1, _coconut_where_new_1)  #81 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapAccumR)  #77 (line in Coconut source)


@instance(Just)  #88 (line in Coconut source)
class _JustWithIndex():  #89 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def __itraverse__(  #90 (line in Coconut source)
        self: T.Any,  #91 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #92 (line in Coconut source)
        ) -> T.Any:  #93 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(Just, func((), self.x))  #93 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #90 (line in Coconut source)

@instance(Nothing)  #96 (line in Coconut source)
class _NothingWithIndex():  #97 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def __itraverse__(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #98 (line in Coconut source)
        return _coconut_tail_call_of(pure)(self)  #98 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #98 (line in Coconut source)

@instance(Identity)  #101 (line in Coconut source)
class _IdentityWithIndex():  #102 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def __itraverse__(self: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #103 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #103 (line in Coconut source)
            Identity, func((), self.runIdentity))  #104 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)

@instance(Array)  #108 (line in Coconut source)
class _ArrayWithIndex():  #109 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def __itraverse__(self: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #110 (line in Coconut source)
        if TYPE_CHECKING:  #111 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((fmap)(lambda y: (i, y), func(i, x))) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #111 (line in Coconut source)
        else:  #111 (line in Coconut source)
            @_coconut_tco  #111 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #111 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
                _coconut_match_check_3 = False  #111 (line in Coconut source)
                if TYPE_CHECKING:  #111 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #111 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #111 (line in Coconut source)
                    i = _coconut_sentinel  #111 (line in Coconut source)
                    x = _coconut_sentinel  #111 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #111 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #111 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
                if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #111 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #111 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_10[0]  #111 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[1]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_3 = True  #111 (line in Coconut source)
                if _coconut_match_check_3:  #111 (line in Coconut source)
                    i = _coconut_match_set_name_i  #111 (line in Coconut source)
                    x = _coconut_match_set_name_x  #111 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #111 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'traverse((def ((i, x)) => func(i, x) |> fmap$(y => (i, y))), assocs(self)) |> fmap$(array$(self.arrBounds))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #111 (line in Coconut source)
                if _coconut_match_check_3 is False:  #111 (line in Coconut source)
                    raise _coconut_FunctionMatchError('traverse((def ((i, x)) => func(i, x) |> fmap$(y => (i, y))), assocs(self)) |> fmap$(array$(self.arrBounds))', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda y: (i, y), func(i, x))  #111 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(_coconut_partial(array, self.arrBounds), traverse((((lambda _coconut_lambda_arg_0: ([((fmap)(lambda y: (i, y), func(i, x))) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), assocs(self)))  #111 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #111 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def _tree_from(  #114 (line in Coconut source)
    path: T.Tuple[int, ...],  #115 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #116 (line in Coconut source)
    t: T.Any  #117 (line in Coconut source)
    ) -> T.Any:  #118 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(  #119 (line in Coconut source)
        Node,  #120 (line in Coconut source)
        func(path, t.rootLabel),  #121 (line in Coconut source)
        itraverse(lambda i, st: _tree_from((*path, i), func, st), t.subForest))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tree_from)  #114 (line in Coconut source)


@instance(Node)  #126 (line in Coconut source)
class _TreeWithIndex():  #127 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def __itraverse__(  #128 (line in Coconut source)
        self,  #129 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #130 (line in Coconut source)
        ) -> T.Any:  #131 (line in Coconut source)
        return _coconut_tail_call_of(_tree_from)((), func, self)  #131 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #128 (line in Coconut source)

__all__ = [  #134 (line in Coconut source)
    "TraversableWithIndex",  #135 (line in Coconut source)
    "itraverse",  #136 (line in Coconut source)
    "ifor",  #137 (line in Coconut source)
    "imapM",  #138 (line in Coconut source)
    "iforM",  #139 (line in Coconut source)
    "imapAccumL",  #140 (line in Coconut source)
    "imapAccumR"]  #141 (line in Coconut source)
