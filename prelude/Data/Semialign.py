#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcc37d270

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/Data/Semialign.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Semialign: zipping that keeps the leftovers (the semialign package).
align pairs up two structures into one of Data.These's Theses, with a This or
a That wherever only one of them has a value:

    align([1, 2, 3], "ab") == [These(1, "a"), These(2, "b"), This(3)]
    align(fd{1: "a", 2: "b"}, fd{2: "c"}) == fd{1: This("a"), 2: These("b", "c")}
    salign([[1], [2]], [[3]]) == [[1, 3], [2]]

Instances: lists, tuples, strs, and other iterables (lazily, by
zip_longest), Maybe, Mappings (Data.Map), NonEmpty, Seq, Tree, Identity,
functions, and any type with an __align__(self, func, other) method (which
does alignWith). unalign works on Maybes, Mappings, and types with an
__unalign__ method; for lists, use Data.These's partitionHereThere.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #18 (line in Coconut source)
from collections.abc import Sequence as _Sequence  #18 (line in Coconut source)

from prelude.base.instances import defines  #20 (line in Coconut source)
from prelude.base.instances import method  #20 (line in Coconut source)
from prelude.base.classes import fmap  #21 (line in Coconut source)
from prelude.base.classes import mappend  #21 (line in Coconut source)
from prelude.base.classes import asTypeOf  #21 (line in Coconut source)
from prelude.base.classes import Polymorphic  #21 (line in Coconut source)
from prelude.base.classes import _is_function  #21 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #21 (line in Coconut source)
from prelude.base.classes import _iterable_like  #21 (line in Coconut source)
from prelude.base.classes import rebuild  #21 (line in Coconut source)
from prelude.base.types import Maybe  #31 (line in Coconut source)
from prelude.base.types import Just  #31 (line in Coconut source)
from prelude.base.types import Nothing  #31 (line in Coconut source)
from prelude.Data.These import These_  #32 (line in Coconut source)
from prelude.Data.These import This  #32 (line in Coconut source)
from prelude.Data.These import That  #32 (line in Coconut source)
from prelude.Data.These import These  #32 (line in Coconut source)
from prelude.Data.These import these  #32 (line in Coconut source)
from prelude.Data.These import mergeThese  #32 (line in Coconut source)
from prelude.Data.These import justHere  #32 (line in Coconut source)
from prelude.Data.These import justThere  #32 (line in Coconut source)
from prelude.Data.These import _from_parts  #32 (line in Coconut source)
from prelude.Data.Map import _sorted_dict  #33 (line in Coconut source)
from prelude.Data.Map import lookup as _lookup  #33 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #34 (line in Coconut source)
from prelude.Data.Sequence import Seq  #35 (line in Coconut source)
from prelude.Data.Tree import Node  #36 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #37 (line in Coconut source)


#: what zip_longest fills a shorter iterable with
_missing = sentinel("_missing")  #41 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def _present(x: T.Any) -> Maybe[T.Any]:  #44 (line in Coconut source)
    if x is _missing:  #45 (line in Coconut source)
        return _coconut_tail_call_of(Nothing)()  #45 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_present)  #44 (line in Coconut source)


def _align_items(func: _coconut.typing.Callable[[These_[T.Any, T.Any]], T.Any], xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #48 (line in Coconut source)
    """alignWith on iterables, lazily (and iterable again when xs and ys are)."""  #49 (line in Coconut source)
    return (starmap)(lambda x, y: func(_from_parts(_present(x), _present(y))), zip_longest(xs, ys, fillvalue=_missing))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_align_items)  #48 (line in Coconut source)


def _is_list_like(x: T.Any) -> bool:  #53 (line in Coconut source)
    """Whether x is a Haskell list: an iterable that isn't a data type or a Mapping."""  #54 (line in Coconut source)
    return (_iterable_like)(x) and not (isinstance)(x, _Mapping) and (_is_plain_tuple(x) or not (isinstance)(x, tuple))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_list_like)  #53 (line in Coconut source)


if TYPE_CHECKING:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    def alignWith(func: _coconut.typing.Callable[[These_[T.Any, T.Any]], T.Any], xs: T.Any, ys: T.Any) -> T.Any:  #58 (line in Coconut source)
        """
    alignWith :: Semialign f => (These a b -> c) -> f a -> f b -> f c
    -- align, then fmap func
    """  #58 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    @_coconut_match_params('0 func, xs, ys', {"func": '_coconut.typing.Callable[[These_[T.Any, T.Any]], T.Any]', "xs": 'T.Any', "ys": 'T.Any', "return": 'T.Any'})  #62 (line in Coconut source)
    def alignWith(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
        """
    alignWith :: Semialign f => (These a b -> c) -> f a -> f b -> f c
    -- align, then fmap func
    """  #58 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #58 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #58 (line in Coconut source)
        while True:  #58 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #58 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #58 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #58 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #58 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #58 (line in Coconut source)
            if not _coconut_match_check_0:  #64 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #64 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #64 (line in Coconut source)
                if TYPE_CHECKING:  #64 (line in Coconut source)
                    xs = _coconut_sentinel  #64 (line in Coconut source)
                    ys = _coconut_sentinel  #64 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #64 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #64 (line in Coconut source)
                    if ((isinstance)(_coconut_match_temp_0, Polymorphic)) and ((isinstance)(_coconut_match_temp_1, Polymorphic)):  #64 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_0  #64 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_1  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)
                    if _coconut_match_set_name_xs is not _coconut_sentinel:  #64 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #64 (line in Coconut source)
                    if _coconut_match_set_name_ys is not _coconut_sentinel:  #64 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #64 (line in Coconut source)

                if _coconut_match_check_0:  #64 (line in Coconut source)

                        return xs  #64 (line in Coconut source)

            if not _coconut_match_check_0:  #65 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #65 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #65 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #65 (line in Coconut source)
                if TYPE_CHECKING:  #65 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                    func = _coconut_sentinel  #65 (line in Coconut source)
                    xs = _coconut_sentinel  #65 (line in Coconut source)
                    ys = _coconut_sentinel  #65 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #65 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #65 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #65 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, Polymorphic):  #65 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_2  #65 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_3  #65 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_4  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
                if _coconut_match_check_0:  #65 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #65 (line in Coconut source)
                        func = _coconut_match_set_name_func  #65 (line in Coconut source)
                    if _coconut_match_set_name_xs is not _coconut_sentinel:  #65 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #65 (line in Coconut source)
                    if _coconut_match_set_name_ys is not _coconut_sentinel:  #65 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #65 (line in Coconut source)

                if _coconut_match_check_0:  #65 (line in Coconut source)

                        try:  #65 (line in Coconut source)
                            _coconut_tre_check_0 = alignWith is _coconut_recursive_func_0  #65 (line in Coconut source)
                        except _coconut.NameError:  #65 (line in Coconut source)
                            _coconut_tre_check_0 = False  #65 (line in Coconut source)
                        if _coconut_tre_check_0:  #65 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(func, (asTypeOf)(xs, ys), ys)  #65 (line in Coconut source)
                            continue  #65 (line in Coconut source)
                        else:  #65 (line in Coconut source)
                            return _coconut_tail_call_of(alignWith)(func, (asTypeOf)(xs, ys), ys)  #65 (line in Coconut source)


            if not _coconut_match_check_0:  #66 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #66 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #66 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #66 (line in Coconut source)
                if TYPE_CHECKING:  #66 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                    func = _coconut_sentinel  #66 (line in Coconut source)
                    xs = _coconut_sentinel  #66 (line in Coconut source)
                    ys = _coconut_sentinel  #66 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #66 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #66 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #66 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, Polymorphic):  #66 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_5  #66 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_6  #66 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_7  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_0 = True  #66 (line in Coconut source)
                if _coconut_match_check_0:  #66 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #66 (line in Coconut source)
                        func = _coconut_match_set_name_func  #66 (line in Coconut source)
                    if _coconut_match_set_name_xs is not _coconut_sentinel:  #66 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #66 (line in Coconut source)
                    if _coconut_match_set_name_ys is not _coconut_sentinel:  #66 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #66 (line in Coconut source)

                if _coconut_match_check_0:  #66 (line in Coconut source)

                        try:  #66 (line in Coconut source)
                            _coconut_tre_check_0 = alignWith is _coconut_recursive_func_0  #66 (line in Coconut source)
                        except _coconut.NameError:  #66 (line in Coconut source)
                            _coconut_tre_check_0 = False  #66 (line in Coconut source)
                        if _coconut_tre_check_0:  #66 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(func, xs, (asTypeOf)(ys, xs))  #66 (line in Coconut source)
                            continue  #66 (line in Coconut source)
                        else:  #66 (line in Coconut source)
                            return _coconut_tail_call_of(alignWith)(func, xs, (asTypeOf)(ys, xs))  #66 (line in Coconut source)


            if not _coconut_match_check_0:  #67 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #67 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #67 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #67 (line in Coconut source)
                if TYPE_CHECKING:  #67 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #67 (line in Coconut source)
                    func = _coconut_sentinel  #67 (line in Coconut source)
                    xs = _coconut_sentinel  #67 (line in Coconut source)
                    ys = _coconut_sentinel  #67 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #67 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #67 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #67 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_8  #67 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_9  #67 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_10  #67 (line in Coconut source)
                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                        _coconut_match_check_0 = True  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #67 (line in Coconut source)
                        func = _coconut_match_set_name_func  #67 (line in Coconut source)
                    if _coconut_match_set_name_xs is not _coconut_sentinel:  #67 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #67 (line in Coconut source)
                    if _coconut_match_set_name_ys is not _coconut_sentinel:  #67 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #67 (line in Coconut source)
                if _coconut_match_check_0 and not ((defines)(xs, "__align__")):  #67 (line in Coconut source)
                    _coconut_match_check_0 = False  #67 (line in Coconut source)

                if _coconut_match_check_0:  #67 (line in Coconut source)

                        if TYPE_CHECKING:  #67 (line in Coconut source)
                            assert (defines)(xs, "__align__")  #67 (line in Coconut source)
                        return _coconut_tail_call_of(method(xs, "__align__"))(func, ys)  #67 (line in Coconut source)

            if not _coconut_match_check_0:  #68 (line in Coconut source)
                if not TYPE_CHECKING:  #68 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut_match_args_len == 3)  #68 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[1], Nothing)) and (_coconut.isinstance(_coconut_match_args[2], Nothing)):  #68 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
                    if TYPE_CHECKING:  #68 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #68 (line in Coconut source)
                    if _coconut_match_args_len == 3:  #68 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[1]  #68 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[2]  #68 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_11, Nothing)) and (_coconut.isinstance(_coconut_match_temp_12, Nothing)):  #68 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Nothing, 'Nothing', 0)  #68 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Nothing, 'Nothing', 0)  #68 (line in Coconut source)
                            if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_14 is not None):  #68 (line in Coconut source)
                                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                                    _coconut_match_check_0 = True  #68 (line in Coconut source)

                if _coconut_match_check_0:  #68 (line in Coconut source)

                        return _coconut_tail_call_of(Nothing)()  #68 (line in Coconut source)

            if not _coconut_match_check_0:  #69 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #69 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #69 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #69 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #69 (line in Coconut source)
                if TYPE_CHECKING:  #69 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #69 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_sentinel  #69 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_sentinel  #69 (line in Coconut source)
                    func = _coconut_sentinel  #69 (line in Coconut source)
                    m = _coconut_sentinel  #69 (line in Coconut source)
                    n = _coconut_sentinel  #69 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #69 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #69 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #69 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_17  #69 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_15  #69 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_16  #69 (line in Coconut source)
                    if not _coconut_match_kwargs:  #69 (line in Coconut source)
                        _coconut_match_check_0 = True  #69 (line in Coconut source)
                if _coconut_match_check_0:  #69 (line in Coconut source)
                    _coconut_match_check_0 = False  #69 (line in Coconut source)
                    if not _coconut_match_check_0:  #69 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_15, Just):  #69 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_15, Just, 'Just', 1)  #69 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #69 (line in Coconut source)
                                _coconut_match_check_0 = True  #69 (line in Coconut source)

                    if not _coconut_match_check_0:  #69 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_15, Nothing):  #69 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  #69 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #69 (line in Coconut source)
                                _coconut_match_check_0 = True  #69 (line in Coconut source)


                if _coconut_match_check_0:  #69 (line in Coconut source)
                    _coconut_match_check_0 = False  #69 (line in Coconut source)
                    if not _coconut_match_check_0:  #69 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, Just):  #69 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_16, Just, 'Just', 1)  #69 (line in Coconut source)
                            if _coconut_match_temp_20 is not None:  #69 (line in Coconut source)
                                _coconut_match_check_0 = True  #69 (line in Coconut source)

                    if not _coconut_match_check_0:  #69 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, Nothing):  #69 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_16, Nothing, 'Nothing', 0)  #69 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #69 (line in Coconut source)
                                _coconut_match_check_0 = True  #69 (line in Coconut source)


                if _coconut_match_check_0:  #69 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #69 (line in Coconut source)
                        func = _coconut_match_set_name_func  #69 (line in Coconut source)
                    if _coconut_match_set_name_m is not _coconut_sentinel:  #69 (line in Coconut source)
                        m = _coconut_match_set_name_m  #69 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #69 (line in Coconut source)
                        n = _coconut_match_set_name_n  #69 (line in Coconut source)

                if _coconut_match_check_0:  #69 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(func(_from_parts(m, n)))  #69 (line in Coconut source)

            if not _coconut_match_check_0:  #70 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[1], NonEmpty)) and (_coconut.isinstance(_coconut_match_args[2], NonEmpty)):  #70 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #70 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #70 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #70 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #70 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #70 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_sentinel  #70 (line in Coconut source)
                    if TYPE_CHECKING:  #70 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #70 (line in Coconut source)
                        func = _coconut_sentinel  #70 (line in Coconut source)
                        x = _coconut_sentinel  #70 (line in Coconut source)
                        xs = _coconut_sentinel  #70 (line in Coconut source)
                        y = _coconut_sentinel  #70 (line in Coconut source)
                        ys = _coconut_sentinel  #70 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #70 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_args[0]  #70 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[1]  #70 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[2]  #70 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_22, NonEmpty)) and (_coconut.isinstance(_coconut_match_temp_23, NonEmpty)):  #70 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, NonEmpty, 'NonEmpty', 2)  #70 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, NonEmpty, 'NonEmpty', 2)  #70 (line in Coconut source)
                            if (_coconut_match_temp_24 is not None) and (_coconut_match_temp_25 is not None):  #70 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_24[0]  #70 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_24[1]  #70 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_25[0]  #70 (line in Coconut source)
                                _coconut_match_set_name_ys = _coconut_match_temp_25[1]  #70 (line in Coconut source)
                                if not _coconut_match_kwargs:  #70 (line in Coconut source)
                                    _coconut_match_check_0 = True  #70 (line in Coconut source)
                    if _coconut_match_check_0:  #70 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #70 (line in Coconut source)
                            func = _coconut_match_set_name_func  #70 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #70 (line in Coconut source)
                            x = _coconut_match_set_name_x  #70 (line in Coconut source)
                        if _coconut_match_set_name_xs is not _coconut_sentinel:  #70 (line in Coconut source)
                            xs = _coconut_match_set_name_xs  #70 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #70 (line in Coconut source)
                            y = _coconut_match_set_name_y  #70 (line in Coconut source)
                        if _coconut_match_set_name_ys is not _coconut_sentinel:  #70 (line in Coconut source)
                            ys = _coconut_match_set_name_ys  #70 (line in Coconut source)

                if _coconut_match_check_0:  #70 (line in Coconut source)

                        return _coconut_tail_call_of(NonEmpty)(func(These(x, y)), list(_align_items(func, xs, ys)))  #70 (line in Coconut source)

            if not _coconut_match_check_0:  #71 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #71 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #71 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #71 (line in Coconut source)
                if TYPE_CHECKING:  #71 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #71 (line in Coconut source)
                    func = _coconut_sentinel  #71 (line in Coconut source)
                    xs = _coconut_sentinel  #71 (line in Coconut source)
                    ys = _coconut_sentinel  #71 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #71 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #71 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #71 (line in Coconut source)
                    if ((isinstance)(_coconut_match_temp_27, Seq)) and ((isinstance)(_coconut_match_temp_28, Seq)):  #71 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_26  #71 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_27  #71 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_28  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_0 = True  #71 (line in Coconut source)
                if _coconut_match_check_0:  #71 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #71 (line in Coconut source)
                        func = _coconut_match_set_name_func  #71 (line in Coconut source)
                    if _coconut_match_set_name_xs is not _coconut_sentinel:  #71 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #71 (line in Coconut source)
                    if _coconut_match_set_name_ys is not _coconut_sentinel:  #71 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #71 (line in Coconut source)

                if _coconut_match_check_0:  #71 (line in Coconut source)

                        return _coconut_tail_call_of(Seq)(*_align_items(func, xs, ys))  #71 (line in Coconut source)

            if not _coconut_match_check_0:  #72 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[1], Identity)) and (_coconut.isinstance(_coconut_match_args[2], Identity)):  #72 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #72 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #72 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #72 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #72 (line in Coconut source)
                    if TYPE_CHECKING:  #72 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #72 (line in Coconut source)
                        func = _coconut_sentinel  #72 (line in Coconut source)
                        x = _coconut_sentinel  #72 (line in Coconut source)
                        y = _coconut_sentinel  #72 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #72 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_args[0]  #72 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_args[1]  #72 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_args[2]  #72 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_29, Identity)) and (_coconut.isinstance(_coconut_match_temp_30, Identity)):  #72 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Identity, 'Identity', 1)  #72 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, Identity, 'Identity', 1)  #72 (line in Coconut source)
                            if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_32 is not None):  #72 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_31[0]  #72 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_32[0]  #72 (line in Coconut source)
                                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                                    _coconut_match_check_0 = True  #72 (line in Coconut source)
                    if _coconut_match_check_0:  #72 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #72 (line in Coconut source)
                            func = _coconut_match_set_name_func  #72 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #72 (line in Coconut source)
                            x = _coconut_match_set_name_x  #72 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #72 (line in Coconut source)
                            y = _coconut_match_set_name_y  #72 (line in Coconut source)
# the subtrees on only one side are mapped whole
                if _coconut_match_check_0:  #72 (line in Coconut source)

                        return _coconut_tail_call_of(Identity)(func(These(x, y)))  #72 (line in Coconut source)


            if not _coconut_match_check_0:  #74 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[1], Node)) and (_coconut.isinstance(_coconut_match_args[2], Node)):  #74 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #74 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #74 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #74 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #74 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #74 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_sentinel  #74 (line in Coconut source)
                    if TYPE_CHECKING:  #74 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #74 (line in Coconut source)
                        func = _coconut_sentinel  #74 (line in Coconut source)
                        x = _coconut_sentinel  #74 (line in Coconut source)
                        xs = _coconut_sentinel  #74 (line in Coconut source)
                        y = _coconut_sentinel  #74 (line in Coconut source)
                        ys = _coconut_sentinel  #74 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #74 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_args[0]  #74 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_args[1]  #74 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_args[2]  #74 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_33, Node)) and (_coconut.isinstance(_coconut_match_temp_34, Node)):  #74 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, Node, 'Node', 2)  #74 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, Node, 'Node', 2)  #74 (line in Coconut source)
                            if (_coconut_match_temp_35 is not None) and (_coconut_match_temp_36 is not None):  #74 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_35[0]  #74 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_35[1]  #74 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_36[0]  #74 (line in Coconut source)
                                _coconut_match_set_name_ys = _coconut_match_temp_36[1]  #74 (line in Coconut source)
                                if not _coconut_match_kwargs:  #74 (line in Coconut source)
                                    _coconut_match_check_0 = True  #74 (line in Coconut source)
                    if _coconut_match_check_0:  #74 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #74 (line in Coconut source)
                            func = _coconut_match_set_name_func  #74 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #74 (line in Coconut source)
                            x = _coconut_match_set_name_x  #74 (line in Coconut source)
                        if _coconut_match_set_name_xs is not _coconut_sentinel:  #74 (line in Coconut source)
                            xs = _coconut_match_set_name_xs  #74 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #74 (line in Coconut source)
                            y = _coconut_match_set_name_y  #74 (line in Coconut source)
                        if _coconut_match_set_name_ys is not _coconut_sentinel:  #74 (line in Coconut source)
                            ys = _coconut_match_set_name_ys  #74 (line in Coconut source)

                if _coconut_match_check_0:  #74 (line in Coconut source)

                        return _coconut_tail_call_of(Node)(func(These(x, y)), alignWith(_coconut_partial(these, _coconut_partial(fmap, _coconut_forward_compose(This, func)), _coconut_partial(fmap, _coconut_forward_compose(That, func)), _coconut_partial(alignWith, func)), xs, ys))  #74 (line in Coconut source)

            if not _coconut_match_check_0:  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #78 (line in Coconut source)
                if TYPE_CHECKING:  #78 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                    func = _coconut_sentinel  #78 (line in Coconut source)
                    xs = _coconut_sentinel  #78 (line in Coconut source)
                    ys = _coconut_sentinel  #78 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #78 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #78 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #78 (line in Coconut source)
                    if ((isinstance)(_coconut_match_temp_38, _Mapping)) and ((isinstance)(_coconut_match_temp_39, _Mapping)):  #78 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_37  #78 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_38  #78 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_39  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
                if _coconut_match_check_0:  #78 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #78 (line in Coconut source)
                        func = _coconut_match_set_name_func  #78 (line in Coconut source)
                    if _coconut_match_set_name_xs is not _coconut_sentinel:  #78 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #78 (line in Coconut source)
                    if _coconut_match_set_name_ys is not _coconut_sentinel:  #78 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #78 (line in Coconut source)

                if _coconut_match_check_0:  #78 (line in Coconut source)

                        return _coconut_tail_call_of(_sorted_dict)(((k, func(_from_parts(_lookup(k, xs), _lookup(k, ys)))) for k in set(xs) | set(ys)))  #79 (line in Coconut source)

            if not _coconut_match_check_0:  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #80 (line in Coconut source)
                if TYPE_CHECKING:  #80 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                    func = _coconut_sentinel  #80 (line in Coconut source)
                    xs = _coconut_sentinel  #80 (line in Coconut source)
                    ys = _coconut_sentinel  #80 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #80 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #80 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #80 (line in Coconut source)
                    if ((_is_list_like)(_coconut_match_temp_41)) and ((_is_list_like)(_coconut_match_temp_42)):  #80 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_40  #80 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_41  #80 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_42  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #80 (line in Coconut source)
                        func = _coconut_match_set_name_func  #80 (line in Coconut source)
                    if _coconut_match_set_name_xs is not _coconut_sentinel:  #80 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #80 (line in Coconut source)
                    if _coconut_match_set_name_ys is not _coconut_sentinel:  #80 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #80 (line in Coconut source)
                if _coconut_match_check_0 and not ((isinstance)(xs, _Sequence)):  #80 (line in Coconut source)
                    _coconut_match_check_0 = False  #80 (line in Coconut source)

                if _coconut_match_check_0:  #80 (line in Coconut source)

                        if TYPE_CHECKING:  #80 (line in Coconut source)
                            assert (isinstance)(xs, _Sequence)  #80 (line in Coconut source)
                        return _coconut_tail_call_of(rebuild)(xs, _align_items(func, xs, ys))  #80 (line in Coconut source)

            if not _coconut_match_check_0:  #83 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #83 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #83 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #83 (line in Coconut source)
                if TYPE_CHECKING:  #83 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #83 (line in Coconut source)
                    func = _coconut_sentinel  #83 (line in Coconut source)
                    xs = _coconut_sentinel  #83 (line in Coconut source)
                    ys = _coconut_sentinel  #83 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #83 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #83 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #83 (line in Coconut source)
                    if ((_is_list_like)(_coconut_match_temp_44)) and ((_is_list_like)(_coconut_match_temp_45)):  #83 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_43  #83 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_44  #83 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_45  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
                if _coconut_match_check_0:  #83 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #83 (line in Coconut source)
                        func = _coconut_match_set_name_func  #83 (line in Coconut source)
                    if _coconut_match_set_name_xs is not _coconut_sentinel:  #83 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #83 (line in Coconut source)
                    if _coconut_match_set_name_ys is not _coconut_sentinel:  #83 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #83 (line in Coconut source)

                if _coconut_match_check_0:  #83 (line in Coconut source)

                        return _coconut_tail_call_of(_align_items)(func, xs, ys)  #83 (line in Coconut source)

            if not _coconut_match_check_0:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #84 (line in Coconut source)
                if TYPE_CHECKING:  #84 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #84 (line in Coconut source)
                    func = _coconut_sentinel  #84 (line in Coconut source)
                    xs = _coconut_sentinel  #84 (line in Coconut source)
                    ys = _coconut_sentinel  #84 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #84 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #84 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #84 (line in Coconut source)
                    if ((_is_function)(_coconut_match_temp_47)) and ((_is_function)(_coconut_match_temp_48)):  #84 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_46  #84 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_47  #84 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_48  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
                if _coconut_match_check_0:  #84 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #84 (line in Coconut source)
                        func = _coconut_match_set_name_func  #84 (line in Coconut source)
                    if _coconut_match_set_name_xs is not _coconut_sentinel:  #84 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #84 (line in Coconut source)
                    if _coconut_match_set_name_ys is not _coconut_sentinel:  #84 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #84 (line in Coconut source)

                if _coconut_match_check_0:  #84 (line in Coconut source)

                        return lambda arg: func(These(xs(arg), ys(arg)))  #84 (line in Coconut source)

            if not _coconut_match_check_0:  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #85 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #85 (line in Coconut source)
                if TYPE_CHECKING:  #85 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #85 (line in Coconut source)
                    xs = _coconut_sentinel  #85 (line in Coconut source)
                    ys = _coconut_sentinel  #85 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #85 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #85 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_49  #85 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_50  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                        _coconut_match_check_0 = True  #85 (line in Coconut source)
                if _coconut_match_check_0:  #85 (line in Coconut source)
                    if _coconut_match_set_name_xs is not _coconut_sentinel:  #85 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #85 (line in Coconut source)
                    if _coconut_match_set_name_ys is not _coconut_sentinel:  #85 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #85 (line in Coconut source)

                if _coconut_match_check_0:  #85 (line in Coconut source)

                        raise TypeError("can't align a {_coconut_format_0} with a {_coconut_format_1} (no Semialign instance)".format(_coconut_format_0=(type(xs).__name__), _coconut_format_1=(type(ys).__name__)))  #86 (line in Coconut source)



            if _coconut_match_check_0 is False:  #58 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def alignWith:', _coconut_match_args)  #58 (line in Coconut source)
            return None  #58 (line in Coconut source)

    _coconut_recursive_func_0 = alignWith  #58 (line in Coconut source)



@_coconut_tco  #89 (line in Coconut source)
def align(xs: T.Any, ys: T.Any) -> T.Any:  #89 (line in Coconut source)
    """
    align :: Semialign f => f a -> f b -> f (These a b)
    -- a These for every position in either: These(x, y) where both have a
    --  value, This(x) where only xs does, and That(y) where only ys does
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(alignWith)(ident, xs, ys)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(align)  #89 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def salign(xs: T.Any, ys: T.Any) -> T.Any:  #98 (line in Coconut source)
    """
    salign :: (Semialign f, Semigroup a) => f a -> f a -> f a
    -- align, mappending the values where both have one
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(alignWith)(_coconut_partial(mergeThese, mappend), xs, ys)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(salign)  #98 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def padZipWith(func: _coconut.typing.Callable[[Maybe[T.Any], Maybe[T.Any]], T.Any], xs: T.Any, ys: T.Any) -> T.Any:  #106 (line in Coconut source)
    """
    padZipWith :: Semialign f => (Maybe a -> Maybe b -> c) -> f a -> f b -> f c
    -- zipWith, with Nothing for a missing value (func takes two arguments)
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(alignWith)(lambda t: func(justHere(t), justThere(t)), xs, ys)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padZipWith)  #106 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def padZip(xs: T.Any, ys: T.Any) -> T.Any:  #114 (line in Coconut source)
    """
    padZip :: Semialign f => f a -> f b -> f (Maybe a, Maybe b)
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(padZipWith)(lambda x, y: (x, y), xs, ys)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(padZip)  #114 (line in Coconut source)


def lpadZipWith(func: _coconut.typing.Callable[[Maybe[T.Any], T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #121 (line in Coconut source)
    """
    lpadZipWith :: (Maybe a -> b -> c) -> [a] -> [b] -> [c]
    -- one result per element of ys, with Nothing once xs runs out (lazy)
    """  #125 (line in Coconut source)
    return ((map)(lambda t: func(justHere(t), t.y), (filter)(lambda t: not (isinstance)(t, This), _align_items(ident, xs, ys))))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lpadZipWith)  #121 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def lpadZip(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[Maybe[T.Any], T.Any])]:  #133 (line in Coconut source)
    """
    lpadZip :: [a] -> [b] -> [(Maybe a, b)]
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(lpadZipWith)(lambda x, y: (x, y), xs, ys)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lpadZip)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def rpadZipWith(func: _coconut.typing.Callable[[T.Any, Maybe[T.Any]], T.Any], xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #140 (line in Coconut source)
    """
    rpadZipWith :: (a -> Maybe b -> c) -> [a] -> [b] -> [c]
    -- one result per element of xs, with Nothing once ys runs out (lazy)
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(lpadZipWith)(lambda y, x: func(x, y), ys, xs)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rpadZipWith)  #140 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def rpadZip(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, Maybe[T.Any]])]:  #148 (line in Coconut source)
    """
    rpadZip :: [a] -> [b] -> [(a, Maybe b)]
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(rpadZipWith)(lambda x, y: (x, y), xs, ys)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rpadZip)  #148 (line in Coconut source)


if TYPE_CHECKING:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def unalign(ts: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #155 (line in Coconut source)
        """
    unalign :: Unalign f => f (These a b) -> (f a, f b)
    -- the here values and the there values, each where it was
    """  #155 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #155 (line in Coconut source)
else:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    @_coconut_match_params('0 ts', {"ts": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, T.Any])'})  #159 (line in Coconut source)
    def unalign(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
        """
    unalign :: Unalign f => f (These a b) -> (f a, f b)
    -- the here values and the there values, each where it was
    """  #155 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #155 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #155 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #155 (line in Coconut source)
        if TYPE_CHECKING:  #155 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #155 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #155 (line in Coconut source)
        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            _coconut_match_set_name_ts = _coconut_sentinel  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                ts = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ts" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ts")  #161 (line in Coconut source)
                _coconut_match_set_name_ts = _coconut_match_temp_51  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                if _coconut_match_set_name_ts is not _coconut_sentinel:  #161 (line in Coconut source)
                    ts = _coconut_match_set_name_ts  #161 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(ts, "__unalign__")):  #161 (line in Coconut source)
                _coconut_match_check_1 = False  #161 (line in Coconut source)

            if _coconut_match_check_1:  #161 (line in Coconut source)

                    if TYPE_CHECKING:  #161 (line in Coconut source)
                        assert (defines)(ts, "__unalign__")  #161 (line in Coconut source)
                    return _coconut_tail_call_of(method(ts, "__unalign__"))()  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #162 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Nothing)):  #162 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
                if TYPE_CHECKING:  #162 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0]  #162 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, Nothing):  #162 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, Nothing, 'Nothing', 0)  #162 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #162 (line in Coconut source)
                            if not _coconut_match_kwargs:  #162 (line in Coconut source)
                                _coconut_match_check_1 = True  #162 (line in Coconut source)

            if _coconut_match_check_1:  #162 (line in Coconut source)

                    return (Nothing(), Nothing())  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Just)):  #163 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #163 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #163 (line in Coconut source)
                if TYPE_CHECKING:  #163 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                    t = _coconut_sentinel  #163 (line in Coconut source)
                if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[0]  #163 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, Just):  #163 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Just, 'Just', 1)  #163 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #163 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_55[0]  #163 (line in Coconut source)
                            if not _coconut_match_kwargs:  #163 (line in Coconut source)
                                _coconut_match_check_1 = True  #163 (line in Coconut source)
                if _coconut_match_check_1:  #163 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #163 (line in Coconut source)
                        t = _coconut_match_set_name_t  #163 (line in Coconut source)

            if _coconut_match_check_1:  #163 (line in Coconut source)

                    return (justHere(t), justThere(t))  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            _coconut_match_set_name_ts = _coconut_sentinel  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                ts = _coconut_sentinel  #164 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ts" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ts")  #164 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_56, _Mapping):  #164 (line in Coconut source)
                    _coconut_match_set_name_ts = _coconut_match_temp_56  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)
                if _coconut_match_set_name_ts is not _coconut_sentinel:  #164 (line in Coconut source)
                    ts = _coconut_match_set_name_ts  #164 (line in Coconut source)

            if _coconut_match_check_1:  #164 (line in Coconut source)

                    return (_coconut_frozendict({k: t.x for k, t in ts.items() if not (isinstance)(t, That)}), _coconut_frozendict({k: t.y for k, t in ts.items() if not (isinstance)(t, This)}))  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #168 (line in Coconut source)
            _coconut_match_set_name_ts = _coconut_sentinel  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #168 (line in Coconut source)
                ts = _coconut_sentinel  #168 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ts" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ts")  #168 (line in Coconut source)
                _coconut_match_set_name_ts = _coconut_match_temp_57  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_match_check_1:  #168 (line in Coconut source)
                if _coconut_match_set_name_ts is not _coconut_sentinel:  #168 (line in Coconut source)
                    ts = _coconut_match_set_name_ts  #168 (line in Coconut source)

            if _coconut_match_check_1:  #168 (line in Coconut source)

                    raise TypeError("can't unalign a {_coconut_format_0} (no Unalign instance)".format(_coconut_format_0=(type(ts).__name__)))  #169 (line in Coconut source)



        if _coconut_match_check_1 is False:  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unalign:', _coconut_match_args)  #155 (line in Coconut source)




@_coconut_tco  #172 (line in Coconut source)
def unalignWith(func: _coconut.typing.Callable[[T.Any], These_[T.Any, T.Any]], xs: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #172 (line in Coconut source)
    """
    unalignWith :: Unalign f => (c -> These a b) -> f c -> (f a, f b)
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(unalign)(fmap(func, xs))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unalignWith)  #172 (line in Coconut source)


__all__ = ["align", "alignWith", "salign", "padZip", "padZipWith", "lpadZip", "lpadZipWith", "rpadZip", "rpadZipWith", "unalign", "unalignWith"]  #179 (line in Coconut source)
