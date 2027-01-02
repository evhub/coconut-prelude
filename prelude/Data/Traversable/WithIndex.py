#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xabdf1b17

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)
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
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #53 (line in Coconut source)
            else:  #52 (line in Coconut source)
                @_coconut_tco  #52 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #52 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)
                    if TYPE_CHECKING:  #52 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut.unmatched  #52 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut.unmatched  #52 (line in Coconut source)
                        i = _coconut.unmatched  #53 (line in Coconut source)
                        x = _coconut.unmatched  #53 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #52 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #52 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #52 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_0[0]  #52 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[1]  #52 (line in Coconut source)
                    if _coconut_match_kwargs:  #52 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)
                    i = _coconut_match_set_name_i  #52 (line in Coconut source)
                    x = _coconut_match_set_name_x  #52 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #52 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #52 (line in Coconut source)
                    return _coconut_tail_call_of(func)(i, x)  #53 (line in Coconut source)

            return traverse(  #52 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _numbered(_coconut_case_t_2))  #53 (line in Coconut source)
        _coconut_case_t_3 = _coconut_sentinel  #55 (line in Coconut source)
        if TYPE_CHECKING:  #55 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #56 (line in Coconut source)
        else:  #55 (line in Coconut source)
            @_coconut_tco  #55 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #55 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
                if TYPE_CHECKING:  #55 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut.unmatched  #55 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #55 (line in Coconut source)
                    i = _coconut.unmatched  #56 (line in Coconut source)
                    x = _coconut.unmatched  #56 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #55 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #55 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #55 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_1[0]  #55 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[1]  #55 (line in Coconut source)
                if _coconut_match_kwargs:  #55 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
                i = _coconut_match_set_name_i  #55 (line in Coconut source)
                x = _coconut_match_set_name_x  #55 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #55 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #55 (line in Coconut source)
                return _coconut_tail_call_of(func)(i, x)  #56 (line in Coconut source)

        return ((fmap)(_coconut_partial(rebuild, _coconut_case_t_3),  #57 (line in Coconut source)
            traverse((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), list(enumerate(toList(_coconut_case_t_3))))))  #56 (line in Coconut source)


else:  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    @_coconut_match_params('0 func, t', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "t": 'T.Any', "return": 'T.Any'})  #41 (line in Coconut source)
    def itraverse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)
        """
    itraverse :: (TraversableWithIndex i t, Applicative f) => (i -> a -> f b) -> t a -> f (t b)
    """  #41 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #41 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #41 (line in Coconut source)
        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #46 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #46 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2  #46 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_3  #46 (line in Coconut source)
                if not _coconut_match_kwargs:  #46 (line in Coconut source)
                    _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                func = _coconut_match_set_name_func  #46 (line in Coconut source)
                t = _coconut_match_set_name_t  #46 (line in Coconut source)
                if (defines)(t, "__itraverse__"):  #46 (line in Coconut source)

                    return _coconut_tail_call_of(method(t, "__itraverse__"))(func)  #46 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut_match_check_0 = False  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #47 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #47 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_4  #47 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, _Mapping):  #47 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_5  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                func = _coconut_match_set_name_func  #47 (line in Coconut source)
                t = _coconut_match_set_name_t  #47 (line in Coconut source)

                keys = tuple(t)  #48 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(  #49 (line in Coconut source)
                    lambda vals: rebuild(t, zip(keys, vals)),  #50 (line in Coconut source)
                    traverse(lambda key: func(key, t[key]), keys))  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #52 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #52 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6  #52 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_7  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                func = _coconut_match_set_name_func  #52 (line in Coconut source)
                t = _coconut_match_set_name_t  #52 (line in Coconut source)
                if (defines)(t, "__traverse__"):  #52 (line in Coconut source)

                    if TYPE_CHECKING:  #52 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #53 (line in Coconut source)
                    else:  #52 (line in Coconut source)
                        @_coconut_tco  #52 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #52 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)
                            if TYPE_CHECKING:  #52 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut.unmatched  #52 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut.unmatched  #52 (line in Coconut source)
                                i = _coconut.unmatched  #53 (line in Coconut source)
                                x = _coconut.unmatched  #53 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #52 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_args[0]  #52 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #52 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_temp_0[0]  #52 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[1]  #52 (line in Coconut source)
                            if _coconut_match_kwargs:  #52 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)
                            i = _coconut_match_set_name_i  #52 (line in Coconut source)
                            x = _coconut_match_set_name_x  #52 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #52 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #52 (line in Coconut source)
                            return _coconut_tail_call_of(func)(i, x)  #53 (line in Coconut source)

                    return _coconut_tail_call_of(traverse)(  #52 (line in Coconut source)
                        (((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _numbered(t))  #53 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut_match_check_0 = False  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #55 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #55 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #55 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_9  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                func = _coconut_match_set_name_func  #55 (line in Coconut source)
                t = _coconut_match_set_name_t  #55 (line in Coconut source)

                if TYPE_CHECKING:  #55 (line in Coconut source)
                    _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #56 (line in Coconut source)
                else:  #55 (line in Coconut source)
                    @_coconut_tco  #55 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #55 (line in Coconut source)
                    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
                        if TYPE_CHECKING:  #55 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut.unmatched  #55 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut.unmatched  #55 (line in Coconut source)
                            i = _coconut.unmatched  #56 (line in Coconut source)
                            x = _coconut.unmatched  #56 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #55 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[0]  #55 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #55 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_1[0]  #55 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[1]  #55 (line in Coconut source)
                        if _coconut_match_kwargs:  #55 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
                        i = _coconut_match_set_name_i  #55 (line in Coconut source)
                        x = _coconut_match_set_name_x  #55 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #55 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #55 (line in Coconut source)
                        return _coconut_tail_call_of(func)(i, x)  #56 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_partial(rebuild, t),  #57 (line in Coconut source)
                    traverse((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), list(enumerate(toList(  #56 (line in Coconut source)
                    t)))))  #57 (line in Coconut source)



        if _coconut_match_check_0 is False:  #41 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def itraverse', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)




@_coconut_tco  #61 (line in Coconut source)
def ifor(t: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #61 (line in Coconut source)
    """
    ifor :: (TraversableWithIndex i t, Applicative f) => t a -> (i -> a -> f b) -> f (t b)
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(itraverse)(func, t)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifor)  #61 (line in Coconut source)


imapM = itraverse  #68 (line in Coconut source)
iforM = ifor  #69 (line in Coconut source)


def imapAccumL(  #72 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #73 (line in Coconut source)
    init: T.Any,  #74 (line in Coconut source)
    t: T.Any) -> (  #75 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, T.Any]):  #76 (line in Coconut source)
    """
    imapAccumL :: TraversableWithIndex i t => (i -> s -> a -> (s, b)) -> s -> t a -> (s, t b)
    """  #79 (line in Coconut source)
    _coconut_where_new_0, _coconut_where_acc_0 = runState(  #81 (line in Coconut source)
        itraverse(lambda i, x: state(lambda s: func(i, s, x)[::-1]), t), init)  #82 (line in Coconut source)


    return (_coconut_where_acc_0, _coconut_where_new_0)  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapAccumL)  #72 (line in Coconut source)


def imapAccumR(  #86 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #87 (line in Coconut source)
    init: T.Any,  #88 (line in Coconut source)
    t: T.Any) -> (  #89 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, T.Any]):  #90 (line in Coconut source)
    """
    imapAccumR :: TraversableWithIndex i t => (i -> s -> a -> (s, b)) -> s -> t a -> (s, t b)
    """  #93 (line in Coconut source)
    _coconut_where_new_1, _coconut_where_acc_1 = runState(  #95 (line in Coconut source)
        forwards(itraverse(lambda i, x: Backwards(state(lambda s: func(i, s, x)[::-1])), t)),  #96 (line in Coconut source)
        init)  #97 (line in Coconut source)


    return (_coconut_where_acc_1, _coconut_where_new_1)  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapAccumR)  #86 (line in Coconut source)


@instance(Just)  #101 (line in Coconut source)
class _JustWithIndex():  #102 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def __itraverse__(  #103 (line in Coconut source)
        self: T.Any,  #104 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #105 (line in Coconut source)
        ) -> T.Any:  #106 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(Just, func((), self.x))  #106 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)

@instance(Nothing)  #109 (line in Coconut source)
class _NothingWithIndex():  #110 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def __itraverse__(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #111 (line in Coconut source)
        return _coconut_tail_call_of(pure)(self)  #111 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #111 (line in Coconut source)

@instance(Identity)  #114 (line in Coconut source)
class _IdentityWithIndex():  #115 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def __itraverse__(self: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #116 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #116 (line in Coconut source)
            Identity, func((), self.runIdentity))  #117 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #116 (line in Coconut source)

@instance(Array)  #121 (line in Coconut source)
class _ArrayWithIndex():  #122 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def __itraverse__(self: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #123 (line in Coconut source)
        if TYPE_CHECKING:  #123 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((fmap)(lambda y: (i, y), func(i, x))) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #124 (line in Coconut source)
        else:  #123 (line in Coconut source)
            @_coconut_tco  #123 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #123 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
                if TYPE_CHECKING:  #123 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut.unmatched  #123 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #123 (line in Coconut source)
                    i = _coconut.unmatched  #124 (line in Coconut source)
                    x = _coconut.unmatched  #124 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #123 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #123 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #123 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #123 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #123 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_10[0]  #123 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10[1]  #123 (line in Coconut source)
                if _coconut_match_kwargs:  #123 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)
                i = _coconut_match_set_name_i  #123 (line in Coconut source)
                x = _coconut_match_set_name_x  #123 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #123 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #123 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda y: (i, y), func(i, x))  #124 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(_coconut_partial(array, self.arrBounds),  #125 (line in Coconut source)
            traverse((((lambda _coconut_lambda_arg_0: ([((fmap)(lambda y: (i, y), func(i, x))) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), assocs(self)))  #124 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #123 (line in Coconut source)

@_coconut_tco  #129 (line in Coconut source)
def _tree_from(  #129 (line in Coconut source)
    path: T.Tuple[int, ...],  #130 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #131 (line in Coconut source)
    t: T.Any  #132 (line in Coconut source)
    ) -> T.Any:  #133 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(  #134 (line in Coconut source)
        Node,  #135 (line in Coconut source)
        func(path, t.rootLabel),  #136 (line in Coconut source)
        itraverse(lambda i, st: _tree_from((*path, i), func, st), t.subForest))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tree_from)  #129 (line in Coconut source)


@instance(Node)  #141 (line in Coconut source)
class _TreeWithIndex():  #142 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def __itraverse__(  #143 (line in Coconut source)
        self,  #144 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #145 (line in Coconut source)
        ) -> T.Any:  #146 (line in Coconut source)
        return _coconut_tail_call_of(_tree_from)((), func, self)  #146 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #143 (line in Coconut source)

__all__ = [  #149 (line in Coconut source)
    "TraversableWithIndex",  #150 (line in Coconut source)
    "itraverse",  #151 (line in Coconut source)
    "ifor",  #152 (line in Coconut source)
    "imapM",  #153 (line in Coconut source)
    "iforM",  #154 (line in Coconut source)
    "imapAccumL",  #155 (line in Coconut source)
    "imapAccumR"]  #156 (line in Coconut source)
