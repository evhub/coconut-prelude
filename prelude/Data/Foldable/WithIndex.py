#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc1f7f24d

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Data/Foldable/WithIndex.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Foldable.WithIndex: folds that also give each element's index (the
indexed-traversable package). See Data.Traversable.WithIndex for what the
indices are.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #8 (line in Coconut source)

from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.classes import mappend  #11 (line in Coconut source)
from prelude.base.classes import mempty  #11 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.foldable import toList  #13 (line in Coconut source)
from prelude.base.foldable import traverse_  #13 (line in Coconut source)
from prelude.base.foldable import foldrM  #13 (line in Coconut source)
from prelude.base.foldable import foldlM  #13 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #14 (line in Coconut source)
from prelude.Data.Traversable.WithIndex import itraverse  #15 (line in Coconut source)


if TYPE_CHECKING:  #18 (line in Coconut source)
    def itoList(t: T.Any) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #18 (line in Coconut source)
        """
    itoList :: FoldableWithIndex i f => f a -> [(i, a)]
    """  #18 (line in Coconut source)

        _coconut_case_item_0 = t  #23 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #23 (line in Coconut source)
        if _coconut.bool():  #23 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #23 (line in Coconut source)
            _coconut_case_t_0 = _coconut_case_item_0  #23 (line in Coconut source)
            if not (defines)(_coconut_case_t_0, "__itraverse__"):  #23 (line in Coconut source)
                return list(_coconut_case_t_0.items())  #23 (line in Coconut source)
        _coconut_case_t_1 = _coconut_sentinel  #24 (line in Coconut source)
        if (defines)(_coconut_case_t_1, "__itraverse__"):  #24 (line in Coconut source)
            return list(getattr(itraverse(lambda i, x: Const([(i, x),]), _coconut_case_t_1), "getConst", ()))  #24 (line in Coconut source)
        _coconut_case_t_2 = _coconut_sentinel  #25 (line in Coconut source)
        return list(enumerate(toList(_coconut_case_t_2)))  #25 (line in Coconut source)


else:  #18 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'T.Any', "return": 'T.List[(_coconut.typing.Tuple[T.Any, T.Any])]'})  #18 (line in Coconut source)
    def itoList(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #18 (line in Coconut source)
        """
    itoList :: FoldableWithIndex i f => f a -> [(i, a)]
    """  #18 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #18 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #18 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #18 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #18 (line in Coconut source)
        if not _coconut_match_check_0:  #23 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #23 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #23 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #23 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, _Mapping):  #23 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_0  #23 (line in Coconut source)
                    if not _coconut_match_kwargs:  #23 (line in Coconut source)
                        _coconut_match_check_0 = True  #23 (line in Coconut source)
            if _coconut_match_check_0:  #23 (line in Coconut source)
                t = _coconut_match_set_name_t  #23 (line in Coconut source)
                if not (defines)(t, "__itraverse__"):  #23 (line in Coconut source)

                    return list(t.items())  #23 (line in Coconut source)
                else:  #23 (line in Coconut source)
                    _coconut_match_check_0 = False  #23 (line in Coconut source)

        if not _coconut_match_check_0:  #24 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #24 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #24 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #24 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_1  #24 (line in Coconut source)
                if not _coconut_match_kwargs:  #24 (line in Coconut source)
                    _coconut_match_check_0 = True  #24 (line in Coconut source)
            if _coconut_match_check_0:  #24 (line in Coconut source)
                t = _coconut_match_set_name_t  #24 (line in Coconut source)
                if (defines)(t, "__itraverse__"):  #24 (line in Coconut source)

                    return list(getattr(itraverse(lambda i, x: Const([(i, x),]), t), "getConst", ()))  #24 (line in Coconut source)
                else:  #24 (line in Coconut source)
                    _coconut_match_check_0 = False  #24 (line in Coconut source)

        if not _coconut_match_check_0:  #25 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #25 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #25 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #25 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_2  #25 (line in Coconut source)
                if not _coconut_match_kwargs:  #25 (line in Coconut source)
                    _coconut_match_check_0 = True  #25 (line in Coconut source)
            if _coconut_match_check_0:  #25 (line in Coconut source)
                t = _coconut_match_set_name_t  #25 (line in Coconut source)

                return list(enumerate(toList(t)))  #25 (line in Coconut source)



        if _coconut_match_check_0 is False:  #18 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def itoList:', _coconut_match_args, _coconut_match_kwargs)  #18 (line in Coconut source)




def ifoldMap(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], t: T.Any) -> T.Any:  #28 (line in Coconut source)
    """
    ifoldMap :: (FoldableWithIndex i f, Monoid m) => (i -> a -> m) -> f a -> m
    """  #31 (line in Coconut source)
    return (  #32 (line in Coconut source)
        (reduce)(mappend,  #35 (line in Coconut source)
        (starmap)(func,  #34 (line in Coconut source)
        itoList(t))  #33 (line in Coconut source)
        , mempty))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldMap)  #28 (line in Coconut source)


ifoldMap_ = ifoldMap  #39 (line in Coconut source)


def ifoldr(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], init: T.Any, t: T.Any) -> T.Any:  #42 (line in Coconut source)
    """
    ifoldr :: FoldableWithIndex i f => (i -> a -> b -> b) -> b -> f a -> b
    """  #45 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        _coconut_lambda_0 = (lambda acc, _coconut_lambda_arg_1: ([(func(i, x, acc)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        @_coconut_tco  #46 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #46 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)
            _coconut_match_check_1 = False  #46 (line in Coconut source)
            if TYPE_CHECKING:  #46 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #46 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #46 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #46 (line in Coconut source)
                acc = _coconut_sentinel  #46 (line in Coconut source)
                i = _coconut_sentinel  #46 (line in Coconut source)
                x = _coconut_sentinel  #46 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #46 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #46 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #46 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #46 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_3[0]  #46 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[1]  #46 (line in Coconut source)
                    if not _coconut_match_kwargs:  #46 (line in Coconut source)
                        _coconut_match_check_1 = True  #46 (line in Coconut source)
            if _coconut_match_check_1:  #46 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #46 (line in Coconut source)
                i = _coconut_match_set_name_i  #46 (line in Coconut source)
                x = _coconut_match_set_name_x  #46 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #46 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'reduce((def (acc, (i, x)) => func(i, x, acc)), itoList(t)[::-1], init)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #46 (line in Coconut source)
            if _coconut_match_check_1 is False:  #46 (line in Coconut source)
                raise _coconut_FunctionMatchError('reduce((def (acc, (i, x)) => func(i, x, acc)), itoList(t)[::-1], init)', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x, acc)  #46 (line in Coconut source)

    return reduce((((lambda acc, _coconut_lambda_arg_1: ([(func(i, x, acc)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), itoList(t)[::-1], init)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldr)  #42 (line in Coconut source)


def ifoldl(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], init: T.Any, t: T.Any) -> T.Any:  #49 (line in Coconut source)
    """
    ifoldl :: FoldableWithIndex i f => (i -> b -> a -> b) -> b -> f a -> b
    """  #52 (line in Coconut source)
    if TYPE_CHECKING:  #53 (line in Coconut source)
        _coconut_lambda_1 = (lambda acc, _coconut_lambda_arg_1: ([(func(i, acc, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #53 (line in Coconut source)
    else:  #53 (line in Coconut source)
        @_coconut_tco  #53 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #53 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
            _coconut_match_check_2 = False  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #53 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #53 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #53 (line in Coconut source)
                acc = _coconut_sentinel  #53 (line in Coconut source)
                i = _coconut_sentinel  #53 (line in Coconut source)
                x = _coconut_sentinel  #53 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #53 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #53 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #53 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #53 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_4[0]  #53 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4[1]  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_2 = True  #53 (line in Coconut source)
            if _coconut_match_check_2:  #53 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #53 (line in Coconut source)
                i = _coconut_match_set_name_i  #53 (line in Coconut source)
                x = _coconut_match_set_name_x  #53 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #53 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'reduce((def (acc, (i, x)) => func(i, acc, x)), itoList(t), init)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #53 (line in Coconut source)
            if _coconut_match_check_2 is False:  #53 (line in Coconut source)
                raise _coconut_FunctionMatchError('reduce((def (acc, (i, x)) => func(i, acc, x)), itoList(t), init)', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, acc, x)  #53 (line in Coconut source)

    return reduce((((lambda acc, _coconut_lambda_arg_1: ([(func(i, acc, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), itoList(t), init)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldl)  #49 (line in Coconut source)


ifoldr_ = ifoldr  #56 (line in Coconut source)
ifoldl_ = ifoldl  #57 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def itraverse_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], t: T.Any) -> T.Any:  #60 (line in Coconut source)
    """
    itraverse_ :: (FoldableWithIndex i t, Applicative f) => (i -> a -> f b) -> t a -> f ()
    """  #63 (line in Coconut source)
    if TYPE_CHECKING:  #64 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #64 (line in Coconut source)
    else:  #64 (line in Coconut source)
        @_coconut_tco  #64 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #64 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)
            _coconut_match_check_3 = False  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #64 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #64 (line in Coconut source)
                i = _coconut_sentinel  #64 (line in Coconut source)
                x = _coconut_sentinel  #64 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #64 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #64 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_5[0]  #64 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5[1]  #64 (line in Coconut source)
                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                        _coconut_match_check_3 = True  #64 (line in Coconut source)
            if _coconut_match_check_3:  #64 (line in Coconut source)
                i = _coconut_match_set_name_i  #64 (line in Coconut source)
                x = _coconut_match_set_name_x  #64 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #64 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'traverse_((def ((i, x)) => func(i, x)), itoList(t))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #64 (line in Coconut source)
            if _coconut_match_check_3 is False:  #64 (line in Coconut source)
                raise _coconut_FunctionMatchError('traverse_((def ((i, x)) => func(i, x)), itoList(t))', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x)  #64 (line in Coconut source)

    return _coconut_tail_call_of(traverse_)((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), itoList(t))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(itraverse_)  #60 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def ifor_(t: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #67 (line in Coconut source)
    """
    ifor_ :: (FoldableWithIndex i t, Applicative f) => t a -> (i -> a -> f b) -> f ()
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(itraverse_)(func, t)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifor_)  #67 (line in Coconut source)


imapM_ = itraverse_  #74 (line in Coconut source)
iforM_ = ifor_  #75 (line in Coconut source)


def iconcatMap(func: _coconut.typing.Callable[[T.Any, T.Any], _coconut.typing.Iterable[T.Any]], t: T.Any) -> T.List[T.Any]:  #78 (line in Coconut source)
    """
    iconcatMap :: FoldableWithIndex i f => (i -> a -> [b]) -> f a -> [b]
    """  #81 (line in Coconut source)
    return (  #82 (line in Coconut source)
        (list)(  #86 (line in Coconut source)
        (flatten)(  #85 (line in Coconut source)
        (starmap)(func,  #84 (line in Coconut source)
        itoList(t)))))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iconcatMap)  #78 (line in Coconut source)


def iany(pred: _coconut.typing.Callable[[T.Any, T.Any], bool], t: T.Any) -> bool:  #90 (line in Coconut source)
    """
    iany :: FoldableWithIndex i f => (i -> a -> Bool) -> f a -> Bool
    """  #93 (line in Coconut source)
    return (  #94 (line in Coconut source)
        (any)(  #97 (line in Coconut source)
        (starmap)(pred,  #96 (line in Coconut source)
        itoList(t))))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iany)  #90 (line in Coconut source)


def iall(pred: _coconut.typing.Callable[[T.Any, T.Any], bool], t: T.Any) -> bool:  #101 (line in Coconut source)
    """
    iall :: FoldableWithIndex i f => (i -> a -> Bool) -> f a -> Bool
    """  #104 (line in Coconut source)
    return (  #105 (line in Coconut source)
        (all)(  #108 (line in Coconut source)
        (starmap)(pred,  #107 (line in Coconut source)
        itoList(t))))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iall)  #101 (line in Coconut source)


def inone(pred: _coconut.typing.Callable[[T.Any, T.Any], bool], t: T.Any) -> bool:  #112 (line in Coconut source)
    """
    inone :: FoldableWithIndex i f => (i -> a -> Bool) -> f a -> Bool
    """  #115 (line in Coconut source)
    return not iany(pred, t)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inone)  #112 (line in Coconut source)


def ifind(pred: _coconut.typing.Callable[[T.Any, T.Any], bool], t: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #119 (line in Coconut source)
    """
    ifind :: FoldableWithIndex i f => (i -> a -> Bool) -> f a -> Maybe (i, a)
    """  #122 (line in Coconut source)
    return next((Just(pair) for pair in itoList(t) if pred(*pair)), nothing)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifind)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def ifoldrM(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], init: T.Any, t: T.Any) -> T.Any:  #126 (line in Coconut source)
    """
    ifoldrM :: (FoldableWithIndex i f, Monad m) => (i -> a -> b -> m b) -> b -> f a -> m b
    """  #129 (line in Coconut source)
    if TYPE_CHECKING:  #130 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0, acc: ([(func(i, x, acc)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #130 (line in Coconut source)
    else:  #130 (line in Coconut source)
        @_coconut_tco  #130 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, acc')  #130 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)
            _coconut_match_check_4 = False  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #130 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #130 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #130 (line in Coconut source)
                i = _coconut_sentinel  #130 (line in Coconut source)
                x = _coconut_sentinel  #130 (line in Coconut source)
                acc = _coconut_sentinel  #130 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #130 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #130 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_6[0]  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6[1]  #130 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_7  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_4 = True  #130 (line in Coconut source)
            if _coconut_match_check_4:  #130 (line in Coconut source)
                i = _coconut_match_set_name_i  #130 (line in Coconut source)
                x = _coconut_match_set_name_x  #130 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #130 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #130 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'foldrM((def ((i, x), acc) => func(i, x, acc)), init, itoList(t))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #130 (line in Coconut source)
            if _coconut_match_check_4 is False:  #130 (line in Coconut source)
                raise _coconut_FunctionMatchError('foldrM((def ((i, x), acc) => func(i, x, acc)), init, itoList(t))', _coconut_match_args, _coconut_match_kwargs)  #130 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x, acc)  #130 (line in Coconut source)

    return _coconut_tail_call_of(foldrM)((((lambda _coconut_lambda_arg_0, acc: ([(func(i, x, acc)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), init, itoList(t))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldrM)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def ifoldlM(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], init: T.Any, t: T.Any) -> T.Any:  #133 (line in Coconut source)
    """
    ifoldlM :: (FoldableWithIndex i f, Monad m) => (i -> b -> a -> m b) -> b -> f a -> m b
    """  #136 (line in Coconut source)
    if TYPE_CHECKING:  #137 (line in Coconut source)
        _coconut_lambda_4 = (lambda acc, _coconut_lambda_arg_1: ([(func(i, acc, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #137 (line in Coconut source)
    else:  #137 (line in Coconut source)
        @_coconut_tco  #137 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #137 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)
            _coconut_match_check_5 = False  #137 (line in Coconut source)
            if TYPE_CHECKING:  #137 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #137 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #137 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #137 (line in Coconut source)
                acc = _coconut_sentinel  #137 (line in Coconut source)
                i = _coconut_sentinel  #137 (line in Coconut source)
                x = _coconut_sentinel  #137 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #137 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #137 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #137 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #137 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_8[0]  #137 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8[1]  #137 (line in Coconut source)
                    if not _coconut_match_kwargs:  #137 (line in Coconut source)
                        _coconut_match_check_5 = True  #137 (line in Coconut source)
            if _coconut_match_check_5:  #137 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #137 (line in Coconut source)
                i = _coconut_match_set_name_i  #137 (line in Coconut source)
                x = _coconut_match_set_name_x  #137 (line in Coconut source)
            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #137 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'foldlM((def (acc, (i, x)) => func(i, acc, x)), init, itoList(t))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #137 (line in Coconut source)
            if _coconut_match_check_5 is False:  #137 (line in Coconut source)
                raise _coconut_FunctionMatchError('foldlM((def (acc, (i, x)) => func(i, acc, x)), init, itoList(t))', _coconut_match_args, _coconut_match_kwargs)  #137 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, acc, x)  #137 (line in Coconut source)

    return _coconut_tail_call_of(foldlM)((((lambda acc, _coconut_lambda_arg_1: ([(func(i, acc, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), init, itoList(t))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldlM)  #133 (line in Coconut source)


__all__ = [  #140 (line in Coconut source)
    "itoList",  #141 (line in Coconut source)
    "ifoldMap",  #142 (line in Coconut source)
    "ifoldMap_",  #143 (line in Coconut source)
    "ifoldr",  #144 (line in Coconut source)
    "ifoldl",  #145 (line in Coconut source)
    "ifoldr_",  #146 (line in Coconut source)
    "ifoldl_",  #147 (line in Coconut source)
    "itraverse_",  #148 (line in Coconut source)
    "ifor_",  #149 (line in Coconut source)
    "imapM_",  #150 (line in Coconut source)
    "iforM_",  #151 (line in Coconut source)
    "iconcatMap",  #152 (line in Coconut source)
    "iany",  #153 (line in Coconut source)
    "iall",  #154 (line in Coconut source)
    "inone",  #155 (line in Coconut source)
    "ifind",  #156 (line in Coconut source)
    "ifoldrM",  #157 (line in Coconut source)
    "ifoldlM"]  #158 (line in Coconut source)
