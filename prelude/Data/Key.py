#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc49f6f90

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../prelude-source/Data/Key.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Key (the keys package): structures whose values each have a key.

    lookup("a", {"a": 1}) == Just(1)
    zipWithKey((k, x, y) => k * (x + y), [1, 2, 3], [10, 20]) == [0, 22]

The keys are Data.Traversable.WithIndex's indices: the key in a mapping, the
position in a list, the index in an Array, the path from the root in a Tree,
and () in a Maybe. A function's keys are what it takes.

Zipping two structures gives what they both have, so two mappings are zipped at
the keys in both of them, and a list is as short as the shorter one.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #16 (line in Coconut source)
from collections.abc import Sequence as _Sequence  #17 (line in Coconut source)

from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import _is_function  #19 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #19 (line in Coconut source)
from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.classes import liftA2  #19 (line in Coconut source)
from prelude.base.classes import mappend  #19 (line in Coconut source)
from prelude.base.classes import rebuild  #19 (line in Coconut source)
from prelude.base.instances import defines  #20 (line in Coconut source)
from prelude.base.instances import method  #20 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Left  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Right  #21 (line in Coconut source)
from prelude.base.types import error  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import iall  #22 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import iany  #22 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import iconcatMap  #22 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifoldlM  #22 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifoldMap  #22 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifoldr  #22 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifoldrM  #22 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifor_  #22 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import itoList  #22 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import itraverse_  #22 (line in Coconut source)
from prelude.Data.Functor.Apply import MaybeApply  #34 (line in Coconut source)
from prelude.Data.Functor.Apply import ap1Right  #34 (line in Coconut source)
from prelude.Data.Functor.WithIndex import imap  #35 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #36 (line in Coconut source)
from prelude.Data.Semigroup.Traversable import _effect  #37 (line in Coconut source)
from prelude.Data.Traversable.WithIndex import ifor  #38 (line in Coconut source)
from prelude.Data.Traversable.WithIndex import imapAccumL  #38 (line in Coconut source)
from prelude.Data.Traversable.WithIndex import imapAccumR  #38 (line in Coconut source)
from prelude.Data.Traversable.WithIndex import itraverse  #38 (line in Coconut source)
from prelude.Data.Tree import Node  #39 (line in Coconut source)


# Keyed:


if TYPE_CHECKING:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def mapWithKey(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #45 (line in Coconut source)
        """
    mapWithKey :: Keyed f => (Key f -> a -> b) -> f a -> f b
    """  #45 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    @_coconut_match_params('0 func, xs', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "xs": 'T.Any', "return": 'T.Any'})  #48 (line in Coconut source)
    def mapWithKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)
        """
    mapWithKey :: Keyed f => (Key f -> a -> b) -> f a -> f b
    """  #45 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

        if TYPE_CHECKING:  #45 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #45 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #45 (line in Coconut source)
        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #50 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #50 (line in Coconut source)
                func = _coconut_sentinel  #50 (line in Coconut source)
                f = _coconut_sentinel  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #50 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #50 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #50 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_1):  #50 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_1  #50 (line in Coconut source)
                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                        _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                func = _coconut_match_set_name_func  #50 (line in Coconut source)
                f = _coconut_match_set_name_f  #50 (line in Coconut source)

                return lambda key: func(key, f(key))  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #51 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #51 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #51 (line in Coconut source)
                func = _coconut_sentinel  #51 (line in Coconut source)
                xs = _coconut_sentinel  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #51 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #51 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2  #51 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_3  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                func = _coconut_match_set_name_func  #51 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #51 (line in Coconut source)

                return _coconut_tail_call_of(imap)(func, xs)  #51 (line in Coconut source)



        if _coconut_match_check_0 is False:  #45 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapWithKey:', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)




@_coconut_tco  #54 (line in Coconut source)
def keyed(xs: T.Any) -> T.Any:  #54 (line in Coconut source)
    """
    keyed :: Keyed f => f a -> f (Key f, a)
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(mapWithKey)((lambda k, x: (k, x)), xs)  #58 (line in Coconut source)


# Zip:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyed)  #54 (line in Coconut source)


if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def zipWith(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> T.Any:  #64 (line in Coconut source)
        """
    zipWith :: Zip f => (a -> b -> c) -> f a -> f b -> f c
    -- for a type of your own, define a __zipWith__(self, func, other) method
    """  #64 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('0 func, xs, ys', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "xs": 'T.Any', "ys": 'T.Any', "return": 'T.Any'})  #68 (line in Coconut source)
    def zipWith(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)
        """
    zipWith :: Zip f => (a -> b -> c) -> f a -> f b -> f c
    -- for a type of your own, define a __zipWith__(self, func, other) method
    """  #64 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        if TYPE_CHECKING:  #64 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #64 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
        if not _coconut_match_check_1:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #70 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #70 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #70 (line in Coconut source)
                func = _coconut_sentinel  #70 (line in Coconut source)
                xs = _coconut_sentinel  #70 (line in Coconut source)
                ys = _coconut_sentinel  #70 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #70 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #70 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #70 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_4  #70 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_5  #70 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_6  #70 (line in Coconut source)
                if not _coconut_match_kwargs:  #70 (line in Coconut source)
                    _coconut_match_check_1 = True  #70 (line in Coconut source)
            if _coconut_match_check_1:  #70 (line in Coconut source)
                func = _coconut_match_set_name_func  #70 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #70 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #70 (line in Coconut source)
                if (defines)(xs, "__zipWith__"):  #70 (line in Coconut source)

                    return _coconut_tail_call_of(method(xs, "__zipWith__"))(func, ys)  #70 (line in Coconut source)
                else:  #70 (line in Coconut source)
                    _coconut_match_check_1 = False  #70 (line in Coconut source)

        if not _coconut_match_check_1:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
            if TYPE_CHECKING:  #71 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #71 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #71 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #71 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #71 (line in Coconut source)
                func = _coconut_sentinel  #71 (line in Coconut source)
                xs = _coconut_sentinel  #71 (line in Coconut source)
                ys = _coconut_sentinel  #71 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #71 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #71 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #71 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7  #71 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_9  #71 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, _Mapping):  #71 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_8  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_1 = True  #71 (line in Coconut source)
            if _coconut_match_check_1:  #71 (line in Coconut source)
                func = _coconut_match_set_name_func  #71 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #71 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #71 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(xs, ((k, func(x, ys[k])) for k, x in xs.items() if k in ys))  #71 (line in Coconut source)

        if not _coconut_match_check_1:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #72 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #72 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #72 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #72 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #72 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #72 (line in Coconut source)
                func = _coconut_sentinel  #72 (line in Coconut source)
                x = _coconut_sentinel  #72 (line in Coconut source)
                xs = _coconut_sentinel  #72 (line in Coconut source)
                y = _coconut_sentinel  #72 (line in Coconut source)
                ys = _coconut_sentinel  #72 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #72 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #72 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #72 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #72 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_10, Node)) and (_coconut.isinstance(_coconut_match_temp_11, Node)):  #72 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Node, 'Node', 2)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Node, 'Node', 2)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_13 is not None):  #72 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #72 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_12[1]  #72 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_13[0]  #72 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_13[1]  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_1 = True  #72 (line in Coconut source)
            if _coconut_match_check_1:  #72 (line in Coconut source)
                func = _coconut_match_set_name_func  #72 (line in Coconut source)
                x = _coconut_match_set_name_x  #72 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #72 (line in Coconut source)
                y = _coconut_match_set_name_y  #72 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #72 (line in Coconut source)

                return _coconut_tail_call_of(Node)(func(x, y), zipWith(_coconut_partial(zipWith, func), xs, ys))  #72 (line in Coconut source)

        if not _coconut_match_check_1:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #73 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #73 (line in Coconut source)
                func = _coconut_sentinel  #73 (line in Coconut source)
                x = _coconut_sentinel  #73 (line in Coconut source)
                xs = _coconut_sentinel  #73 (line in Coconut source)
                y = _coconut_sentinel  #73 (line in Coconut source)
                ys = _coconut_sentinel  #73 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #73 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #73 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #73 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #73 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_14, NonEmpty)) and (_coconut.isinstance(_coconut_match_temp_15, NonEmpty)):  #73 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, NonEmpty, 'NonEmpty', 2)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, NonEmpty, 'NonEmpty', 2)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None):  #73 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[0]  #73 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_16[1]  #73 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_17[0]  #73 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_17[1]  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_1 = True  #73 (line in Coconut source)
            if _coconut_match_check_1:  #73 (line in Coconut source)
                func = _coconut_match_set_name_func  #73 (line in Coconut source)
                x = _coconut_match_set_name_x  #73 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #73 (line in Coconut source)
                y = _coconut_match_set_name_y  #73 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #73 (line in Coconut source)

                return _coconut_tail_call_of(NonEmpty)(func(x, y), zipWith(func, xs, ys))  #73 (line in Coconut source)

        if not _coconut_match_check_1:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #74 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #74 (line in Coconut source)
                func = _coconut_sentinel  #74 (line in Coconut source)
                xs = _coconut_sentinel  #74 (line in Coconut source)
                ys = _coconut_sentinel  #74 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #74 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #74 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #74 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_18  #74 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_20  #74 (line in Coconut source)
                if (_is_listlike)(_coconut_match_temp_19):  #74 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_19  #74 (line in Coconut source)
                    if not _coconut_match_kwargs:  #74 (line in Coconut source)
                        _coconut_match_check_1 = True  #74 (line in Coconut source)
            if _coconut_match_check_1:  #74 (line in Coconut source)
                func = _coconut_match_set_name_func  #74 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #74 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #74 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(xs, map(func, xs, ys))  #74 (line in Coconut source)

        if not _coconut_match_check_1:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #75 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #75 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #75 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #75 (line in Coconut source)
                func = _coconut_sentinel  #75 (line in Coconut source)
                xs = _coconut_sentinel  #75 (line in Coconut source)
                ys = _coconut_sentinel  #75 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #75 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #75 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #75 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_21  #75 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_22  #75 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_23  #75 (line in Coconut source)
                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                    _coconut_match_check_1 = True  #75 (line in Coconut source)
            if _coconut_match_check_1:  #75 (line in Coconut source)
                func = _coconut_match_set_name_func  #75 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #75 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #75 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(func, xs, ys)  #75 (line in Coconut source)



        if _coconut_match_check_1 is False:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\zipWith:', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)




@_coconut_tco  #78 (line in Coconut source)
def _is_listlike(xs: T.Any) -> bool:  #78 (line in Coconut source)
    """Whether xs is a sequence of its elements, and not a data type."""  #79 (line in Coconut source)
    if TYPE_CHECKING:  #80 (line in Coconut source)
        return (isinstance)(xs, _Sequence) and (not (isinstance)(xs, tuple) or _is_plain_tuple(xs))  #80 (line in Coconut source)
    else:  #80 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(xs, _Sequence)  #80 (line in Coconut source)
        if not _coconut_tail_operand_0:  #80 (line in Coconut source)
            return _coconut_tail_operand_0  #80 (line in Coconut source)
        if not (isinstance)(xs, tuple):  #80 (line in Coconut source)
            return True  #80 (line in Coconut source)
        return _coconut_tail_call_of(_is_plain_tuple)(xs)  #80 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_listlike)  #78 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def zip(xs: T.Any, ys: T.Any) -> T.Any:  #83 (line in Coconut source)
    """
    zip :: Zip f => f a -> f b -> f (a, b)
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(zipWith)((lambda x, y: (x, y)), xs, ys)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def zap(fs: T.Any, xs: T.Any) -> T.Any:  #90 (line in Coconut source)
    """
    zap :: Zip f => f (a -> b) -> f a -> f b
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(zipWith)((lambda f, x: f(x)), fs, xs)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zap)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def zipWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> T.Any:  #97 (line in Coconut source)
    """
    zipWithKey :: ZipWithKey f => (Key f -> a -> b -> c) -> f a -> f b -> f c
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(zap)(mapWithKey((lambda k, x: lambda y: func(k, x, y)), xs), ys)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithKey)  #97 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def zapWithKey(fs: T.Any, xs: T.Any) -> T.Any:  #104 (line in Coconut source)
    """
    zapWithKey :: ZipWithKey f => f (Key f -> a -> b) -> f a -> f b
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(zipWithKey)((lambda k, f, x: f(k, x)), fs, xs)  #108 (line in Coconut source)


# Lookup, Indexable, and Adjustable:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zapWithKey)  #104 (line in Coconut source)


if TYPE_CHECKING:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def lookup(key: T.Any, xs: T.Any) -> Maybe[T.Any]:  #114 (line in Coconut source)
        """
    lookup :: Lookup f => Key f -> f a -> Maybe a
    """  #114 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    @_coconut_match_params('0 key, xs', {"key": 'T.Any', "xs": 'T.Any', "return": 'Maybe[T.Any]'})  #117 (line in Coconut source)
    def lookup(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
        """
    lookup :: Lookup f => Key f -> f a -> Maybe a
    """  #114 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        if TYPE_CHECKING:  #114 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #114 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #114 (line in Coconut source)
        if not _coconut_match_check_2:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #119 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #119 (line in Coconut source)
                key = _coconut_sentinel  #119 (line in Coconut source)
                xs = _coconut_sentinel  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #119 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #119 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_24  #119 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_25, _Mapping):  #119 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_25  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_2 = True  #119 (line in Coconut source)
            if _coconut_match_check_2:  #119 (line in Coconut source)
                key = _coconut_match_set_name_key  #119 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #119 (line in Coconut source)

                if key in xs:  #119 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(xs[key])  #119 (line in Coconut source)
                return nothing  #119 (line in Coconut source)

        if not _coconut_match_check_2:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #120 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #120 (line in Coconut source)
                x = _coconut_sentinel  #120 (line in Coconut source)
            if _coconut_match_args_len == 2:  #120 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #120 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 0) and (_coconut.isinstance(_coconut_match_temp_27, Node)):  #120 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Node, 'Node', 2)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_28[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_2 = True  #120 (line in Coconut source)
            if _coconut_match_check_2:  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #120 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def lookup:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #120 (line in Coconut source)

        if not _coconut_match_check_2:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #121 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #121 (line in Coconut source)
                i = _coconut_sentinel  #121 (line in Coconut source)
                path = _coconut_sentinel  #121 (line in Coconut source)
                xs = _coconut_sentinel  #121 (line in Coconut source)
            if _coconut_match_args_len == 2:  #121 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #121 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut.list(_coconut_match_args[0])  #121 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #121 (line in Coconut source)
                    if (_coconut.len(_coconut_match_temp_29) >= 1) and (_coconut.isinstance(_coconut_match_temp_30, Node)):  #121 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_29[0]  #121 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Node, 'Node', 2)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #121 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_temp_29[1:]  #121 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_31[1]  #121 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_32  #121 (line in Coconut source)
                            if not _coconut_match_kwargs:  #121 (line in Coconut source)
                                _coconut_match_check_2 = True  #121 (line in Coconut source)
            if _coconut_match_check_2:  #121 (line in Coconut source)
                i = _coconut_match_set_name_i  #121 (line in Coconut source)
                path = _coconut_match_set_name_path  #121 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #121 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #121 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def lookup:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)

                return _coconut_tail_call_of(_lookup_below)(tuple(path), lookup(i, xs))  #121 (line in Coconut source)

        if not _coconut_match_check_2:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #122 (line in Coconut source)
                key = _coconut_sentinel  #122 (line in Coconut source)
                xs = _coconut_sentinel  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #122 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #122 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_33  #122 (line in Coconut source)
                if (_is_listlike)(_coconut_match_temp_34):  #122 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_34  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_2 = True  #122 (line in Coconut source)
            if _coconut_match_check_2:  #122 (line in Coconut source)
                key = _coconut_match_set_name_key  #122 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #122 (line in Coconut source)

                if 0 <= key < len(xs):  #122 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(xs[key])  #122 (line in Coconut source)
                return nothing  #122 (line in Coconut source)

        if not _coconut_match_check_2:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #123 (line in Coconut source)
                key = _coconut_sentinel  #123 (line in Coconut source)
                f = _coconut_sentinel  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #123 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #123 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_35  #123 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_36):  #123 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_36  #123 (line in Coconut source)
                    if not _coconut_match_kwargs:  #123 (line in Coconut source)
                        _coconut_match_check_2 = True  #123 (line in Coconut source)
            if _coconut_match_check_2:  #123 (line in Coconut source)
                key = _coconut_match_set_name_key  #123 (line in Coconut source)
                f = _coconut_match_set_name_f  #123 (line in Coconut source)

                return _coconut_tail_call_of(Just)(f(key))  #123 (line in Coconut source)

        if not _coconut_match_check_2:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #124 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #124 (line in Coconut source)
                key = _coconut_sentinel  #124 (line in Coconut source)
                xs = _coconut_sentinel  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #124 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #124 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_37  #124 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_38  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_2 = True  #124 (line in Coconut source)
            if _coconut_match_check_2:  #124 (line in Coconut source)
                key = _coconut_match_set_name_key  #124 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #124 (line in Coconut source)

                return next((Just(x) for k, x in itoList(xs) if k == key), nothing)  #124 (line in Coconut source)



        if _coconut_match_check_2 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lookup:', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)




if TYPE_CHECKING:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def _lookup_below(path: T.Tuple[int, ...], subtree: Maybe[T.Any]) -> Maybe[T.Any]:  #127 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    @_coconut_match_params('2 path, subtree', {"path": 'T.Tuple[int, ...]', "subtree": 'Maybe[T.Any]', "return": 'Maybe[T.Any]'})  #128 (line in Coconut source)
    def _lookup_below(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        if TYPE_CHECKING:  #127 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #127 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        if not _coconut_match_check_3:  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #129 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #129 (line in Coconut source)
                path = _coconut_sentinel  #129 (line in Coconut source)
                xs = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Just):  #129 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, Just, 'Just', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_40[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_3 = True  #129 (line in Coconut source)
            if _coconut_match_check_3:  #129 (line in Coconut source)
                path = _coconut_match_set_name_path  #129 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #129 (line in Coconut source)

                return _coconut_tail_call_of(lookup)(path, xs)  #129 (line in Coconut source)

        if not _coconut_match_check_3:  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
            if _coconut_match_args_len == 2:  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_3 = True  #130 (line in Coconut source)
            if _coconut_match_check_3:  #130 (line in Coconut source)

                return nothing  #130 (line in Coconut source)



        if _coconut_match_check_3 is False:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lookup_below:', _coconut_match_args, _coconut_match_kwargs)  #127 (line in Coconut source)




@_coconut_tco  #133 (line in Coconut source)
def index(xs: T.Any, key: T.Any) -> T.Any:  #133 (line in Coconut source)
    """
    index :: Indexable f => f a -> Key f -> a
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(_found)(key, lookup(key, xs))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #133 (line in Coconut source)


if TYPE_CHECKING:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def _found(key: T.Any, found: Maybe[T.Any]) -> T.Any:  #140 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #140 (line in Coconut source)
else:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    @_coconut_match_params('2 key, found', {"key": 'T.Any', "found": 'Maybe[T.Any]', "return": 'T.Any'})  #141 (line in Coconut source)
    def _found(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #140 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #140 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #140 (line in Coconut source)

        if TYPE_CHECKING:  #140 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #140 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #140 (line in Coconut source)
        if not _coconut_match_check_4:  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #142 (line in Coconut source)
                x = _coconut_sentinel  #142 (line in Coconut source)
            if _coconut_match_args_len == 2:  #142 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Just):  #142 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Just, 'Just', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #142 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_42[0]  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_4 = True  #142 (line in Coconut source)
            if _coconut_match_check_4:  #142 (line in Coconut source)
                x = _coconut_match_set_name_x  #142 (line in Coconut source)

                return x  #142 (line in Coconut source)

        if not _coconut_match_check_4:  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #143 (line in Coconut source)
                key = _coconut_sentinel  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #143 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_4 = True  #143 (line in Coconut source)
            if _coconut_match_check_4:  #143 (line in Coconut source)
                key = _coconut_match_set_name_key  #143 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"Data.Key.index: there's nothing at {key!r}")  #143 (line in Coconut source)



        if _coconut_match_check_4 is False:  #140 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _found:', _coconut_match_args, _coconut_match_kwargs)  #140 (line in Coconut source)




@_coconut_tco  #146 (line in Coconut source)
def lookupDefault(key: T.Any, xs: T.Any) -> Maybe[T.Any]:  #146 (line in Coconut source)
    """
    lookupDefault :: Indexable f => Key f -> f a -> Maybe a
    -- index, for a structure that has something at every key
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(Just)(index(xs, key))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupDefault)  #146 (line in Coconut source)


if TYPE_CHECKING:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def adjust(func: _coconut.typing.Callable[[T.Any], T.Any], key: T.Any, xs: T.Any) -> T.Any:  #154 (line in Coconut source)
        """
    adjust :: Adjustable f => (a -> a) -> Key f -> f a -> f a
    -- changes what's at a key, if there's anything there
    """  #154 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    @_coconut_match_params('0 func, key, xs', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "key": 'T.Any', "xs": 'T.Any', "return": 'T.Any'})  #158 (line in Coconut source)
    def adjust(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
        """
    adjust :: Adjustable f => (a -> a) -> Key f -> f a -> f a
    -- changes what's at a key, if there's anything there
    """  #154 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #154 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

        if TYPE_CHECKING:  #154 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #154 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #154 (line in Coconut source)
        if not _coconut_match_check_5:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #160 (line in Coconut source)
                func = _coconut_sentinel  #160 (line in Coconut source)
                key = _coconut_sentinel  #160 (line in Coconut source)
                f = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("f" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #160 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #160 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("f")  #160 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_43  #160 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_44  #160 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_45):  #160 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_45  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_5 = True  #160 (line in Coconut source)
            if _coconut_match_check_5:  #160 (line in Coconut source)
                func = _coconut_match_set_name_func  #160 (line in Coconut source)
                key = _coconut_match_set_name_key  #160 (line in Coconut source)
                f = _coconut_match_set_name_f  #160 (line in Coconut source)

                return lambda k: func(f(k)) if k == key else f(k)  #160 (line in Coconut source)

        if not _coconut_match_check_5:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #161 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #161 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #161 (line in Coconut source)
                func = _coconut_sentinel  #161 (line in Coconut source)
                key = _coconut_sentinel  #161 (line in Coconut source)
                xs = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #161 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #161 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #161 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_46  #161 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_47  #161 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_48  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_5 = True  #161 (line in Coconut source)
            if _coconut_match_check_5:  #161 (line in Coconut source)
                func = _coconut_match_set_name_func  #161 (line in Coconut source)
                key = _coconut_match_set_name_key  #161 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #161 (line in Coconut source)

                return _coconut_tail_call_of(mapWithKey)((lambda k, x: func(x) if k == key else x), xs)  #161 (line in Coconut source)



        if _coconut_match_check_5 is False:  #154 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def adjust:', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)




@_coconut_tco  #164 (line in Coconut source)
def replace(key: T.Any, x: T.Any, xs: T.Any) -> T.Any:  #164 (line in Coconut source)
    """
    replace :: Adjustable f => Key f -> a -> f a -> f a
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(const(x), key, xs)  #168 (line in Coconut source)


# FoldableWithKey:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replace)  #164 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def toKeyedList(xs: T.Any) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #174 (line in Coconut source)
    """
    toKeyedList :: FoldableWithKey t => t a -> [(Key t, a)]
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(itoList)(xs)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toKeyedList)  #174 (line in Coconut source)


foldMapWithKey = ifoldMap  #181 (line in Coconut source)
foldrWithKey = ifoldr  #182 (line in Coconut source)


def foldlWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], x: T.Any, xs: T.Any) -> T.Any:  #185 (line in Coconut source)
    """
    foldlWithKey :: FoldableWithKey t => (b -> Key t -> a -> b) -> b -> t a -> b
    """  #188 (line in Coconut source)
    if TYPE_CHECKING:  #189 (line in Coconut source)
        _coconut_lambda_0 = (lambda acc, _coconut_lambda_arg_1: ([(func(acc, k, y)) for [k, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #189 (line in Coconut source)
    else:  #189 (line in Coconut source)
        @_coconut_tco  #189 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #189 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)
            _coconut_match_check_6 = False  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #189 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #189 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #189 (line in Coconut source)
                acc = _coconut_sentinel  #189 (line in Coconut source)
                k = _coconut_sentinel  #189 (line in Coconut source)
                y = _coconut_sentinel  #189 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #189 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #189 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #189 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #189 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_49) == 2):  #189 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_49[0]  #189 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_49[1]  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_6 = True  #189 (line in Coconut source)
            if _coconut_match_check_6:  #189 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #189 (line in Coconut source)
                k = _coconut_match_set_name_k  #189 (line in Coconut source)
                y = _coconut_match_set_name_y  #189 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #189 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'reduce((def (acc, (k, y)) => func(acc, k, y)), itoList(xs), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #189 (line in Coconut source)
            if _coconut_match_check_6 is False:  #189 (line in Coconut source)
                raise _coconut_FunctionMatchError('reduce((def (acc, (k, y)) => func(acc, k, y)), itoList(xs), x)', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)
            return _coconut_tail_call_of(func)(acc, k, y)  #189 (line in Coconut source)

    return reduce((((lambda acc, _coconut_lambda_arg_1: ([(func(acc, k, y)) for [k, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), itoList(xs), x)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithKey)  #185 (line in Coconut source)


foldrWithKey_ = foldrWithKey  #192 (line in Coconut source)
foldlWithKey_ = foldlWithKey  #193 (line in Coconut source)
foldrWithKeyM = ifoldrM  #194 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def foldlWithKeyM(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], x: T.Any, xs: T.Any) -> T.Any:  #197 (line in Coconut source)
    """
    foldlWithKeyM :: (FoldableWithKey t, Monad m) => (b -> Key t -> a -> m b) -> b -> t a -> m b
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(ifoldlM)((lambda k, acc, y: func(acc, k, y)), x, xs)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithKeyM)  #197 (line in Coconut source)


traverseWithKey_ = itraverse_  #204 (line in Coconut source)
forWithKey_ = ifor_  #205 (line in Coconut source)
mapWithKeyM_ = itraverse_  #206 (line in Coconut source)
forWithKeyM_ = ifor_  #207 (line in Coconut source)
concatMapWithKey = iconcatMap  #208 (line in Coconut source)
anyWithKey = iany  #209 (line in Coconut source)
allWithKey = iall  #210 (line in Coconut source)


def findWithKey(pred: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> Maybe[T.Any]:  #213 (line in Coconut source)
    """
    findWithKey :: FoldableWithKey t => (Key t -> a -> Bool) -> t a -> Maybe a
    """  #216 (line in Coconut source)
    return next((Just(x) for k, x in itoList(xs) if pred(k, x)), nothing)  #217 (line in Coconut source)


# TraversableWithKey:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findWithKey)  #213 (line in Coconut source)


traverseWithKey = itraverse  #223 (line in Coconut source)
mapWithKeyM = itraverse  #224 (line in Coconut source)
forWithKey = ifor  #225 (line in Coconut source)
forWithKeyM = ifor  #226 (line in Coconut source)
mapAccumWithKeyL = imapAccumL  #227 (line in Coconut source)
mapAccumWithKeyR = imapAccumR  #228 (line in Coconut source)
mapWithKeyDefault = imap  #229 (line in Coconut source)
foldMapWithKeyDefault = ifoldMap  #230 (line in Coconut source)


# For what isn't empty:


def foldMapWithKey1(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #236 (line in Coconut source)
    """
    foldMapWithKey1 :: (FoldableWithKey1 t, Semigroup m) => (Key t -> a -> m) -> t a -> m
    """  #239 (line in Coconut source)
    return reduce(mappend, [func(k, x) for k, x in itoList(xs)])  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapWithKey1)  #236 (line in Coconut source)


foldMapWithKeyDefault1 = foldMapWithKey1  #243 (line in Coconut source)
foldMapWithKey1Default = foldMapWithKey1  #244 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def traverseWithKey1(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #247 (line in Coconut source)
    """
    traverseWithKey1 :: (TraversableWithKey1 t, Apply f) => (Key t -> a -> f b) -> t a -> f (t b)
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(_effect)(  #251 (line in Coconut source)
        "traverseWithKey1", (asTypeOf)(itraverse((lambda k, x: MaybeApply(Left(func(k, x)))), xs), MaybeApply(Right(None))))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithKey1)  #247 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def traverseWithKey1_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #256 (line in Coconut source)
    """
    traverseWithKey1_ :: (FoldableWithKey1 t, Apply f) => (Key t -> a -> f b) -> t a -> f ()
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(()), reduce(ap1Right, [func(k, x) for k, x in itoList(xs)]))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithKey1_)  #256 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def forWithKey1_(xs: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #263 (line in Coconut source)
    """
    forWithKey1_ :: (FoldableWithKey1 t, Apply f) => t a -> (Key t -> a -> f b) -> f ()
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(traverseWithKey1_)(func, xs)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forWithKey1_)  #263 (line in Coconut source)


_coconut_op_U21 = index  #271 (line in Coconut source)


__all__ = ["_coconut_op_U21",  #274 (line in Coconut source)
    "mapWithKey",  #276 (line in Coconut source)
    "keyed",  #277 (line in Coconut source)
    "zipWith",  #278 (line in Coconut source)
    "zip",  #279 (line in Coconut source)
    "zap",  #280 (line in Coconut source)
    "zipWithKey",  #281 (line in Coconut source)
    "zapWithKey",  #282 (line in Coconut source)
    "lookup",  #283 (line in Coconut source)
    "index",  #284 (line in Coconut source)
    "lookupDefault",  #285 (line in Coconut source)
    "adjust",  #286 (line in Coconut source)
    "replace",  #287 (line in Coconut source)
    "toKeyedList",  #288 (line in Coconut source)
    "foldMapWithKey",  #289 (line in Coconut source)
    "foldrWithKey",  #290 (line in Coconut source)
    "foldlWithKey",  #291 (line in Coconut source)
    "foldrWithKey_",  #292 (line in Coconut source)
    "foldlWithKey_",  #293 (line in Coconut source)
    "foldrWithKeyM",  #294 (line in Coconut source)
    "foldlWithKeyM",  #295 (line in Coconut source)
    "traverseWithKey_",  #296 (line in Coconut source)
    "forWithKey_",  #297 (line in Coconut source)
    "mapWithKeyM_",  #298 (line in Coconut source)
    "forWithKeyM_",  #299 (line in Coconut source)
    "concatMapWithKey",  #300 (line in Coconut source)
    "anyWithKey",  #301 (line in Coconut source)
    "allWithKey",  #302 (line in Coconut source)
    "findWithKey",  #303 (line in Coconut source)
    "traverseWithKey",  #304 (line in Coconut source)
    "mapWithKeyM",  #305 (line in Coconut source)
    "forWithKey",  #306 (line in Coconut source)
    "forWithKeyM",  #307 (line in Coconut source)
    "mapAccumWithKeyL",  #308 (line in Coconut source)
    "mapAccumWithKeyR",  #309 (line in Coconut source)
    "mapWithKeyDefault",  #310 (line in Coconut source)
    "foldMapWithKeyDefault",  #311 (line in Coconut source)
    "foldMapWithKey1",  #312 (line in Coconut source)
    "foldMapWithKeyDefault1",  #313 (line in Coconut source)
    "foldMapWithKey1Default",  #314 (line in Coconut source)
    "traverseWithKey1",  #315 (line in Coconut source)
    "traverseWithKey1_",  #316 (line in Coconut source)
    "forWithKey1_"]  #317 (line in Coconut source)
