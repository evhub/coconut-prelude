#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x91857734

# Compiled with Coconut version 3.4.0-post_dev17
# This file was compiled from ../../prelude-source/Control/Foldl.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Foldl (the foldl package): left folds as values, which can be
combined and then run together in one pass over the data.

    import prelude.Control.Foldl as L
    L.fold(L.sum, [1, 2, 3]) == 6
    L.fold(L.sum / L.length, [1, 2, 3, 4]) == 2.5       # one pass, even over an iterator
    L.fold(liftA2(of(tuple), L.minimum, L.maximum), xs)

A Fold is an Applicative (so liftA2 and <*> combine folds), and does
arithmetic on its results; premap, prefilter, and handles (with any of
Control.Lens's folds) change what it's given. A FoldM is a Fold whose steps
are actions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)
from math import sqrt as _sqrt  #17 (line in Coconut source)

from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import mappend  #19 (line in Coconut source)
from prelude.base.classes import mempty  #19 (line in Coconut source)
from prelude.base.classes import liftA2  #19 (line in Coconut source)
from prelude.base.foldable import foldlM  #20 (line in Coconut source)
from prelude.base.foldable import toList  #20 (line in Coconut source)
from prelude.base.foldable import _push  #20 (line in Coconut source)
from prelude.base.foldable import _pushed  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.newtype import Newtype  #22 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.base.types import gt  #23 (line in Coconut source)
from prelude.Control.Lens.Fold import toListOf  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Control.Lens.Fold import folded  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Control.Lens.Fold import filtered  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Control.Lens.Type import Fold as _Optic  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #26 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #27 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #27 (line in Coconut source)
from prelude.System.Random import randomRIO  #28 (line in Coconut source)


# (this module defines its own versions of these)
_map = map  #32 (line in Coconut source)
_scan = scan  #33 (line in Coconut source)
_list = list  #34 (line in Coconut source)
_dict = frozendict  #35 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    class _coconut_data_fields_Fold(_coconut.data_ops, _coconut.typing.Tuple['_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]', 'T.Any', '_coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #38 (line in Coconut source)
        __match_args__ = ('step', 'begin', 'done')  #38 (line in Coconut source)
        def __new__(cls, step: '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]', begin: 'T.Any', done: '_coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]'):  #38 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def step(self) -> '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def begin(self) -> 'T.Any':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def done(self) -> '_coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    class _coconut_data_fields_Fold(_coconut.typing.NamedTuple("Fold", [("step", '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]'), ("begin", 'T.Any'), ("done", '_coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #38 (line in Coconut source)
        __slots__ = ()  #38 (line in Coconut source)
class Fold(_coconut_data_fields_Fold[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #38 (line in Coconut source)
    """
    data Fold a b = forall x. Fold (x -> a -> x) x (x -> b)
    -- a left fold: the step, the initial accumulator, and a function that
    --  gets the result from the last one
    """  #43 (line in Coconut source)

    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('step', 'begin', 'done')  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]  #38 (line in Coconut source)
        begin: T.Any  #38 (line in Coconut source)
        done: _coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, begin, done,) = _coconut.data_field_getters(3)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> Fold[_coconut_typevar_A_0, _coconut_typevar_C_0]:  #45 (line in Coconut source)
        return Fold(self.step, self.begin, _coconut_base_compose(self.done, (func, 0, False)))  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    def __pure__(x: T.Any) -> Fold[T.Any, T.Any]:  #48 (line in Coconut source)
        return Fold(lambda _, _x: (), (), const(x))  #48 (line in Coconut source)


    def __ap__(self, other: Fold[_coconut_typevar_A_0, T.Any]) -> Fold[_coconut_typevar_A_0, T.Any]:  #50 (line in Coconut source)
        if TYPE_CHECKING:  #50 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0, a: ([((self.step(x, a), other.step(y, a))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #51 (line in Coconut source)
        else:  #50 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0, a')  #50 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)
                _coconut_match_check_0 = False  #50 (line in Coconut source)
                if TYPE_CHECKING:  #50 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #50 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #50 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #50 (line in Coconut source)
                    x = _coconut_sentinel  #50 (line in Coconut source)
                    y = _coconut_sentinel  #50 (line in Coconut source)
                    a = _coconut_sentinel  #50 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #50 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #50 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #50 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #50 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #50 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #50 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_0[1]  #50 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_1  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    x = _coconut_match_set_name_x  #50 (line in Coconut source)
                    y = _coconut_match_set_name_y  #50 (line in Coconut source)
                    a = _coconut_match_set_name_a  #50 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #50 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((x, y), a) => (self.step(x, a), other.step(y, a))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)
                if _coconut_match_check_0 is False:  #50 (line in Coconut source)
                    raise _coconut_FunctionMatchError('(def ((x, y), a) => (self.step(x, a), other.step(y, a))),', _coconut_match_args)  #50 (line in Coconut source)
                return (self.step(x, a), other.step(y, a))  #51 (line in Coconut source)

        if TYPE_CHECKING:  #50 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(T.cast(T.Any, self).done(x)(other.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #53 (line in Coconut source)
        else:  #50 (line in Coconut source)
            @_coconut_tco  #50 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #50 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)
                _coconut_match_check_1 = False  #50 (line in Coconut source)
                if TYPE_CHECKING:  #50 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #50 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #50 (line in Coconut source)
                    x = _coconut_sentinel  #50 (line in Coconut source)
                    y = _coconut_sentinel  #50 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #50 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #50 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
                if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #50 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #50 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #50 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_2[1]  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_1 = True  #50 (line in Coconut source)
                if _coconut_match_check_1:  #50 (line in Coconut source)
                    x = _coconut_match_set_name_x  #50 (line in Coconut source)
                    y = _coconut_match_set_name_y  #50 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #50 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((x, y)) => T.cast(T.Any, self).done(x)(other.done(y))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)
                if _coconut_match_check_1 is False:  #50 (line in Coconut source)
                    raise _coconut_FunctionMatchError('(def ((x, y)) => T.cast(T.Any, self).done(x)(other.done(y))),', _coconut_match_args)  #50 (line in Coconut source)
                return _coconut_tail_call_of(T.cast(T.Any, self).done(x))(other.done(y))  #53 (line in Coconut source)

        return Fold(  #50 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0, a: ([((self.step(x, a), other.step(y, a))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #51 (line in Coconut source)
            (self.begin, other.begin),  #52 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(T.cast(T.Any, self).done(x)(other.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #53 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __mappend__(self, other: Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]) -> Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]:  #56 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #56 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def __mempty__() -> Fold[T.Any, T.Any]:  #59 (line in Coconut source)
        return _coconut_tail_call_of(Fold.__pure__)(mempty)  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Fold[T.Any, T.Any]:  #61 (line in Coconut source)
        return _coconut_tail_call_of(premap)(f, fmap(g, self))  #61 (line in Coconut source)


    @_coconut_tco  #63 (line in Coconut source)
    def __extract__(self) -> _coconut_typevar_B_0:  #63 (line in Coconut source)
        return _coconut_tail_call_of(self.done)(self.begin)  #63 (line in Coconut source)


    def __duplicate__(self) -> Fold[_coconut_typevar_A_0, Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #65 (line in Coconut source)
        return Fold(self.step, self.begin, lambda x: Fold(self.step, x, self.done))  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def _with(self, op: T.Any, other: T.Any, flipped: bool=False) -> Fold[_coconut_typevar_A_0, T.Any]:  #67 (line in Coconut source)
        if not (isinstance)(other, Fold):  #68 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(lambda x: op(other, x) if flipped else op(x, other), self)  #68 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(op, self, other)  #69 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #72 (line in Coconut source)
    def __add__(self, other: T.Any) -> Fold[_coconut_typevar_A_0, T.Any]:  # type: ignore[override]  #72 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.add), other)  # type: ignore[override]  #72 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #74 (line in Coconut source)
    def __radd__(self, other: T.Any) -> Fold[_coconut_typevar_A_0, T.Any]:  # type: ignore[override]  #74 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.add), other, True)  # type: ignore[override]  #74 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __sub__(self, other: T.Any) -> Fold[_coconut_typevar_A_0, T.Any]:  #76 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut_minus), other)  #76 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> Fold[_coconut_typevar_A_0, T.Any]:  #78 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut_minus), other, True)  #78 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #80 (line in Coconut source)
    def __mul__(self, other: T.Any) -> Fold[_coconut_typevar_A_0, T.Any]:  # type: ignore[override]  #80 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.mul), other)  # type: ignore[override]  #80 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #82 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> Fold[_coconut_typevar_A_0, T.Any]:  # type: ignore[override]  #82 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.mul), other, True)  # type: ignore[override]  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> Fold[_coconut_typevar_A_0, T.Any]:  #84 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.truediv), other)  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> Fold[_coconut_typevar_A_0, T.Any]:  #86 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.truediv), other, True)  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __floordiv__(self, other: T.Any) -> Fold[_coconut_typevar_A_0, T.Any]:  #88 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.floordiv), other)  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __rfloordiv__(self, other: T.Any) -> Fold[_coconut_typevar_A_0, T.Any]:  #90 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.floordiv), other, True)  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __mod__(self, other: T.Any) -> Fold[_coconut_typevar_A_0, T.Any]:  #92 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.mod), other)  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __rmod__(self, other: T.Any) -> Fold[_coconut_typevar_A_0, T.Any]:  #94 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.mod), other, True)  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __pow__(self, other: T.Any) -> Fold[_coconut_typevar_A_0, T.Any]:  #96 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.pow), other)  #96 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def __rpow__(self, other: T.Any) -> Fold[_coconut_typevar_A_0, T.Any]:  #98 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.pow), other, True)  #98 (line in Coconut source)


    @_coconut_tco  #100 (line in Coconut source)
    def __neg__(self) -> Fold[_coconut_typevar_A_0, T.Any]:  #100 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda x: -x, self)  #100 (line in Coconut source)


    @_coconut_tco  #102 (line in Coconut source)
    def __abs__(self) -> Fold[_coconut_typevar_A_0, T.Any]:  #102 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(abs, self)  #102 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'begin', 'done'))  #102 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #105 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #105 (line in Coconut source)
if TYPE_CHECKING:  #105 (line in Coconut source)
    class _coconut_data_fields_FoldM(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]', 'T.Any', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #105 (line in Coconut source)
        __match_args__ = ('step', 'begin', 'done')  #105 (line in Coconut source)
        def __new__(cls, step: '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]', begin: 'T.Any', done: '_coconut.typing.Callable[[T.Any], T.Any]') -> 'FoldM[_coconut_typevar_A_1, _coconut.typing.Any]':  #105 (line in Coconut source)
            raise _coconut.NotImplementedError()  #105 (line in Coconut source)
        @_coconut.property  #105 (line in Coconut source)
        def step(self) -> '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]':  #105 (line in Coconut source)
            raise _coconut.NotImplementedError()  #105 (line in Coconut source)
        @_coconut.property  #105 (line in Coconut source)
        def begin(self) -> 'T.Any':  #105 (line in Coconut source)
            raise _coconut.NotImplementedError()  #105 (line in Coconut source)
        @_coconut.property  #105 (line in Coconut source)
        def done(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #105 (line in Coconut source)
            raise _coconut.NotImplementedError()  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    class _coconut_data_fields_FoldM(_coconut.typing.NamedTuple("FoldM", [("step", '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]'), ("begin", 'T.Any'), ("done", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #105 (line in Coconut source)
        __slots__ = ()  #105 (line in Coconut source)
class FoldM(_coconut_data_fields_FoldM[_coconut_typevar_A_1, _coconut_typevar_B_1], _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #105 (line in Coconut source)
    """
    data FoldM m a b = forall x. FoldM (x -> a -> m x) (m x) (x -> m b)
    """  #108 (line in Coconut source)

    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('step', 'begin', 'done')  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]  #105 (line in Coconut source)
        begin: T.Any  #105 (line in Coconut source)
        done: _coconut.typing.Callable[[T.Any], T.Any]  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, begin, done,) = _coconut.data_field_getters(3)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_1], T.Any]) -> FoldM[_coconut_typevar_A_1, T.Any]:  #110 (line in Coconut source)
        return FoldM(self.step, self.begin, lambda x: (fmap)(func, self.done(x)))  #111 (line in Coconut source)


    @staticmethod  #113 (line in Coconut source)
    def __pure__(x: T.Any) -> FoldM[T.Any, T.Any]:  #114 (line in Coconut source)
        return FoldM(lambda _, _x: pure(()), pure(()), lambda _: pure(x))  #114 (line in Coconut source)


    def __ap__(self, other: FoldM[_coconut_typevar_A_1, T.Any]) -> FoldM[_coconut_typevar_A_1, T.Any]:  #116 (line in Coconut source)
        if TYPE_CHECKING:  #116 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0, a: ([(liftA2((_coconut_comma_op), self.step(x, a), other.step(y, a))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #117 (line in Coconut source)
        else:  #116 (line in Coconut source)
            @_coconut_tco  #116 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0, a')  #116 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
                _coconut_match_check_2 = False  #116 (line in Coconut source)
                if TYPE_CHECKING:  #116 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #116 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #116 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #116 (line in Coconut source)
                    x = _coconut_sentinel  #116 (line in Coconut source)
                    y = _coconut_sentinel  #116 (line in Coconut source)
                    a = _coconut_sentinel  #116 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #116 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #116 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #116 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #116 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #116 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #116 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[1]  #116 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_4  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_2 = True  #116 (line in Coconut source)
                if _coconut_match_check_2:  #116 (line in Coconut source)
                    x = _coconut_match_set_name_x  #116 (line in Coconut source)
                    y = _coconut_match_set_name_y  #116 (line in Coconut source)
                    a = _coconut_match_set_name_a  #116 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #116 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((x, y), a) => liftA2((,), self.step(x, a), other.step(y, a))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)
                if _coconut_match_check_2 is False:  #116 (line in Coconut source)
                    raise _coconut_FunctionMatchError('(def ((x, y), a) => liftA2((,), self.step(x, a), other.step(y, a))),', _coconut_match_args)  #116 (line in Coconut source)
                return _coconut_tail_call_of(liftA2)((_coconut_comma_op), self.step(x, a), other.step(y, a))  #117 (line in Coconut source)

        @_coconut_tco  #116 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #116 (line in Coconut source)
        def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
            _coconut_match_check_3 = False  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #116 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #116 (line in Coconut source)
                x = _coconut_sentinel  #116 (line in Coconut source)
                y = _coconut_sentinel  #116 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #116 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #116 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #116 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #116 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5[0]  #116 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_5[1]  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_3 = True  #116 (line in Coconut source)
            if _coconut_match_check_3:  #116 (line in Coconut source)
                x = _coconut_match_set_name_x  #116 (line in Coconut source)
                y = _coconut_match_set_name_y  #116 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #116 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((x, y)) => liftA2((def (f: T.Any, z) => f(z)), self.done(x), other.done(y))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)
            if _coconut_match_check_3 is False:  #116 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((x, y)) => liftA2((def (f: T.Any, z) => f(z)), self.done(x), other.done(y))),', _coconut_match_args)  #116 (line in Coconut source)
            @_coconut_tco  #116 (line in Coconut source)
            def _coconut_lambda_4(f: T.Any, z):  #119 (line in Coconut source)
                return _coconut_tail_call_of(f)(z)  #119 (line in Coconut source)
            if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None,  #116 (line in Coconut source)
                {"T": lambda: T})  #119 (line in Coconut source)



            return _coconut_tail_call_of(liftA2)((_coconut_lambda_4), self.done(x), other.done(y))  #121 (line in Coconut source)

        return FoldM(  #116 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0, a: ([(liftA2((_coconut_comma_op), self.step(x, a), other.step(y, a))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #117 (line in Coconut source)
            liftA2((_coconut_comma_op), self.begin, other.begin),  #118 (line in Coconut source)
            (_coconut_lambda_3))  #119 (line in Coconut source)


    @_coconut_tco  #122 (line in Coconut source)
    def __mappend__(self, other: FoldM[_coconut_typevar_A_1, _coconut_typevar_B_1]) -> FoldM[_coconut_typevar_A_1, _coconut_typevar_B_1]:  #122 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #122 (line in Coconut source)


    @staticmethod  #124 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def __mempty__() -> FoldM[T.Any, T.Any]:  #125 (line in Coconut source)
        return _coconut_tail_call_of(FoldM.__pure__)(mempty)  #125 (line in Coconut source)


    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> FoldM[T.Any, T.Any]:  #127 (line in Coconut source)
        return FoldM(lambda x, a: self.step(x, f(a)), self.begin, lambda x: (fmap)(g, self.done(x)))  #128 (line in Coconut source)


# Running folds:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'begin', 'done'))  #128 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #134 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def fold(f: Fold[_coconut_typevar_A_2, _coconut_typevar_B_2], xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut_typevar_B_2:  #134 (line in Coconut source)
    """
    fold :: Foldable f => Fold a b -> f a -> b
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(f.done)(reduce(f.step, toList(xs), f.begin))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def foldM(f: FoldM[T.Any, T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #141 (line in Coconut source)
    """
    foldM :: (Foldable f, Monad m) => FoldM m a b -> f a -> m b
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of((bind))(f.begin, (lambda x: (bind)(foldlM(f.step, x, xs), f.done)))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #141 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #148 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def scan(f: Fold[_coconut_typevar_A_3, _coconut_typevar_B_3], xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut.typing.Iterable[_coconut_typevar_B_3]:  #148 (line in Coconut source)
    """
    scan :: Fold a b -> [a] -> [b]
    -- the result after each element, starting with none of them (lazily)
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of((_map))(f.done, _scan(f.step, xs, f.begin))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #148 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def prescan(f: Fold[T.Any, T.Any], xs: T.Any) -> T.Any:  #156 (line in Coconut source)
    """
    prescan :: Traversable t => Fold a b -> t a -> t b
    -- the result before each element
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(_along)(f, xs, 0)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prescan)  #156 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def postscan(f: Fold[T.Any, T.Any], xs: T.Any) -> T.Any:  #164 (line in Coconut source)
    """
    postscan :: Traversable t => Fold a b -> t a -> t b
    -- the result after each element
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(_along)(f, xs, 1)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postscan)  #164 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _along(f: Fold[T.Any, T.Any], xs: T.Any, start: int) -> T.Any:  #172 (line in Coconut source)
    from prelude.Control.Lens.Internal import refill  #173 (line in Coconut source)
    from prelude.Control.Lens.Traversal import traversed  #174 (line in Coconut source)
    return _coconut_tail_call_of(refill)(traversed, xs, _coconut_iter_getitem(scan(f, toList(xs)), _coconut.slice(start, None)))  #175 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #172 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #181 (line in Coconut source)

def _Fold1(step: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_A_4], _coconut_typevar_A_4]) -> Fold[_coconut_typevar_A_4, Maybe[_coconut_typevar_A_4]]:  #181 (line in Coconut source)
    """
    _Fold1 :: (a -> a -> a) -> Fold a (Maybe a)
    -- a fold with no initial accumulator, which gives Nothing for no elements
    """  #185 (line in Coconut source)
    return Fold(lambda m, x: Just(step(m.x, x)) if (isinstance)(m, Just) else Just(x), nothing, ident)  #186 (line in Coconut source)


#: mconcat :: Monoid a => Fold a a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_Fold1)  #181 (line in Coconut source)


mconcat: Fold[T.Any, T.Any] = Fold(mappend, mempty, ident)  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)


def foldMap(func: _coconut.typing.Callable[[T.Any], T.Any], done: _coconut.typing.Callable[[T.Any], T.Any]) -> Fold[T.Any, T.Any]:  #193 (line in Coconut source)
    """
    foldMap :: Monoid w => (a -> w) -> (w -> b) -> Fold a b
    """  #196 (line in Coconut source)
    return Fold(lambda acc, x: (mappend)(acc, func(x)), mempty, done)  #197 (line in Coconut source)


#: head :: Fold a (Maybe a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #193 (line in Coconut source)


head: Fold[T.Any, Maybe[T.Any]] = _Fold1(lambda x, _: x)  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)

#: last :: Fold a (Maybe a)
last: Fold[T.Any, Maybe[T.Any]] = _Fold1(lambda _, x: x)  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #207 (line in Coconut source)

def lastDef(default: _coconut_typevar_A_5) -> Fold[_coconut_typevar_A_5, _coconut_typevar_A_5]:  #207 (line in Coconut source)
    """
    lastDef :: a -> Fold a a
    """  #210 (line in Coconut source)
    return Fold(lambda _, x: x, default, ident)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastDef)  #207 (line in Coconut source)


def lastN(n: int) -> Fold[T.Any, T.List[T.Any]]:  #214 (line in Coconut source)
    """
    lastN :: Int -> Fold a [a]
    """  #217 (line in Coconut source)
    return Fold(lambda acc, x: (*acc, x)[-n:] if n > 0 else (), (), _list)  #218 (line in Coconut source)


#: null :: Fold a Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastN)  #214 (line in Coconut source)


null: Fold[T.Any, bool] = Fold(lambda _, _x: False, True, ident)  #222 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #222 (line in Coconut source)

#: length :: Fold a Int
length: Fold[T.Any, int] = Fold(lambda n, _: n + 1, 0, ident)  #225 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #225 (line in Coconut source)

genericLength = length  #227 (line in Coconut source)

#: and :: Fold Bool Bool
and_: Fold[bool, bool] = Fold(lambda x, y: x and y, True, ident)  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #230 (line in Coconut source)

#: or :: Fold Bool Bool
or_: Fold[bool, bool] = Fold(lambda x, y: x or y, False, ident)  #233 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #233 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #236 (line in Coconut source)

def all(pred: _coconut.typing.Callable[[_coconut_typevar_A_6], bool]) -> Fold[_coconut_typevar_A_6, bool]:  #236 (line in Coconut source)
    """
    all :: (a -> Bool) -> Fold a Bool
    """  #239 (line in Coconut source)
    return Fold(lambda ok, x: ok and pred(x), True, ident)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #236 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #243 (line in Coconut source)

def any(pred: _coconut.typing.Callable[[_coconut_typevar_A_7], bool]) -> Fold[_coconut_typevar_A_7, bool]:  #243 (line in Coconut source)
    """
    any :: (a -> Bool) -> Fold a Bool
    """  #246 (line in Coconut source)
    return Fold(lambda ok, x: ok or pred(x), False, ident)  #247 (line in Coconut source)


#: sum :: Num a => Fold a a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #243 (line in Coconut source)


sum: Fold[T.Any, T.Any] = Fold((_coconut.operator.add), 0, ident)  #251 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #251 (line in Coconut source)

#: product :: Num a => Fold a a
product: Fold[T.Any, T.Any] = Fold((_coconut.operator.mul), 1, ident)  #254 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #254 (line in Coconut source)


@_coconut_match_params('1 _coconut_match_arg_0, x')  #257 (line in Coconut source)
def _next_mean(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #257 (line in Coconut source)
    _coconut_match_check_4 = False  #257 (line in Coconut source)
    if TYPE_CHECKING:  #257 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_sentinel  #257 (line in Coconut source)
        _coconut_match_set_name_m = _coconut_sentinel  #257 (line in Coconut source)
        _coconut_match_set_name_s = _coconut_sentinel  #257 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #257 (line in Coconut source)
        n = _coconut_sentinel  #257 (line in Coconut source)
        m = _coconut_sentinel  #257 (line in Coconut source)
        s = _coconut_sentinel  #257 (line in Coconut source)
        x = _coconut_sentinel  #257 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #257 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #257 (line in Coconut source)
    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #257 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_args[0]  #257 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #257 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 3):  #257 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_6[0]  #257 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_match_temp_6[1]  #257 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_6[2]  #257 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_7  #257 (line in Coconut source)
            if not _coconut_match_kwargs:  #257 (line in Coconut source)
                _coconut_match_check_4 = True  #257 (line in Coconut source)
    if _coconut_match_check_4:  #257 (line in Coconut source)
        n = _coconut_match_set_name_n  #257 (line in Coconut source)
        m = _coconut_match_set_name_m  #257 (line in Coconut source)
        s = _coconut_match_set_name_s  #257 (line in Coconut source)
        x = _coconut_match_set_name_x  #257 (line in Coconut source)
    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #257 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _next_mean((n, m, s), x) = (n + 1, m + d / (n + 1), s + d * d * n / (n + 1)) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #257 (line in Coconut source)
    if _coconut_match_check_4 is False:  #257 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _next_mean((n, m, s), x) = (n + 1, m + d / (n + 1), s + d * d * n / (n + 1)) where:', _coconut_match_args)  #257 (line in Coconut source)

    _coconut_where_d_0 = x - m  #258 (line in Coconut source)


#: mean :: Fractional a => Fold a a
#: -- the numerically stable mean (0 if there are no elements)
    return (n + 1, m + _coconut_where_d_0 / (n + 1), s + _coconut_where_d_0 * _coconut_where_d_0 * n / (n + 1))  #257 (line in Coconut source)

if TYPE_CHECKING:  #257 (line in Coconut source)
    @_coconut_match_signature(_next_mean)  # type: ignore  #257 (line in Coconut source)
    def _next_mean(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #257 (line in Coconut source)


mean: Fold[T.Any, T.Any] = Fold(_next_mean, (0, 0, 0), _coconut.operator.itemgetter((1)))  #263 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #263 (line in Coconut source)

#: variance :: Fractional a => Fold a a
#: -- the population variance
if TYPE_CHECKING:  #267 (line in Coconut source)
    _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(s / n if n else 0) for [n, _coconut_wildcard, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #267 (line in Coconut source)
else:  #267 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #267 (line in Coconut source)
    def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #267 (line in Coconut source)
        _coconut_match_check_5 = False  #267 (line in Coconut source)
        if TYPE_CHECKING:  #267 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #267 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #267 (line in Coconut source)
            n = _coconut_sentinel  #267 (line in Coconut source)
            s = _coconut_sentinel  #267 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #267 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #267 (line in Coconut source)
        if _coconut_match_args_len == 1:  #267 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[0]  #267 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 3):  #267 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_8[0]  #267 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8[2]  #267 (line in Coconut source)
                if not _coconut_match_kwargs:  #267 (line in Coconut source)
                    _coconut_match_check_5 = True  #267 (line in Coconut source)
        if _coconut_match_check_5:  #267 (line in Coconut source)
            n = _coconut_match_set_name_n  #267 (line in Coconut source)
            s = _coconut_match_set_name_s  #267 (line in Coconut source)
        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #267 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'variance: Fold[T.Any, T.Any] = Fold(_next_mean, (0, 0, 0), (def ((n, _, s)) => s / n if n else 0))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #267 (line in Coconut source)
        if _coconut_match_check_5 is False:  #267 (line in Coconut source)
            raise _coconut_FunctionMatchError('variance: Fold[T.Any, T.Any] = Fold(_next_mean, (0, 0, 0), (def ((n, _, s)) => s / n if n else 0))', _coconut_match_args)  #267 (line in Coconut source)
        return s / n if n else 0  #267 (line in Coconut source)

variance: Fold[T.Any, T.Any] = Fold(_next_mean, (0, 0, 0), (((lambda _coconut_lambda_arg_0: ([(s / n if n else 0) for [n, _coconut_wildcard, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)))  #267 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #267 (line in Coconut source)

#: std :: Floating a => Fold a a
#: -- the population standard deviation
std: Fold[T.Any, float] = Fold(variance.step, variance.begin, _coconut_base_compose(variance.done, (_sqrt, 0, False)))  #271 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #271 (line in Coconut source)

#: maximum :: Ord a => Fold a (Maybe a)
maximum: Fold[T.Any, Maybe[T.Any]] = _Fold1(max)  #274 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #274 (line in Coconut source)

#: minimum :: Ord a => Fold a (Maybe a)
minimum: Fold[T.Any, Maybe[T.Any]] = _Fold1(min)  #277 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #277 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def maximumBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Fold[T.Any, Maybe[T.Any]]:  #280 (line in Coconut source)
    """
    maximumBy :: (a -> a -> Ordering) -> Fold a (Maybe a)
    -- the last one, if there are several
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(_Fold1)(lambda x, y: x if cmp(x, y) == gt else y)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy)  #280 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def minimumBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Fold[T.Any, Maybe[T.Any]]:  #288 (line in Coconut source)
    """
    minimumBy :: (a -> a -> Ordering) -> Fold a (Maybe a)
    -- the first one, if there are several
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(_Fold1)(lambda x, y: y if cmp(x, y) == gt else x)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy)  #288 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def elem(x: T.Any) -> Fold[T.Any, bool]:  #296 (line in Coconut source)
    """
    elem :: Eq a => a -> Fold a Bool
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(any)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #296 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def notElem(x: T.Any) -> Fold[T.Any, bool]:  #303 (line in Coconut source)
    """
    notElem :: Eq a => a -> Fold a Bool
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(all)((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #303 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #310 (line in Coconut source)

def find(pred: _coconut.typing.Callable[[_coconut_typevar_A_8], bool]) -> Fold[_coconut_typevar_A_8, Maybe[_coconut_typevar_A_8]]:  #310 (line in Coconut source)
    """
    find :: (a -> Bool) -> Fold a (Maybe a)
    """  #313 (line in Coconut source)
    return Fold(lambda m, x: Just(x) if not (isinstance)(m, Just) and pred(x) else m, nothing, ident)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #310 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def lookup(key: T.Any) -> Fold[(_coconut.typing.Tuple[T.Any, T.Any]), Maybe[T.Any]]:  #317 (line in Coconut source)
    """
    lookup :: Eq a => a -> Fold (a, b) (Maybe b)
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(fmap, _coconut.operator.itemgetter((1))), find(_coconut_base_compose((_coconut.operator.itemgetter((0))), ((_coconut_complex_partial(_coconut.operator.eq, {1: key}, 2, ())), 0, False))))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #317 (line in Coconut source)


def findIndex(pred: _coconut.typing.Callable[[T.Any], bool]) -> Fold[T.Any, Maybe[int]]:  #324 (line in Coconut source)
    """
    findIndex :: (a -> Bool) -> Fold a (Maybe Int)
    """  #327 (line in Coconut source)
    if TYPE_CHECKING:  #328 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0, x: ([((i + 1, Just(i) if not (isinstance)(m, Just) and pred(x) else m)) for [i, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #328 (line in Coconut source)
    else:  #328 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, x')  #328 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #328 (line in Coconut source)
            _coconut_match_check_6 = False  #328 (line in Coconut source)
            if TYPE_CHECKING:  #328 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #328 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #328 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #328 (line in Coconut source)
                i = _coconut_sentinel  #328 (line in Coconut source)
                m = _coconut_sentinel  #328 (line in Coconut source)
                x = _coconut_sentinel  #328 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #328 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #328 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #328 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #328 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #328 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #328 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_9[0]  #328 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_9[1]  #328 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #328 (line in Coconut source)
                    if not _coconut_match_kwargs:  #328 (line in Coconut source)
                        _coconut_match_check_6 = True  #328 (line in Coconut source)
            if _coconut_match_check_6:  #328 (line in Coconut source)
                i = _coconut_match_set_name_i  #328 (line in Coconut source)
                m = _coconut_match_set_name_m  #328 (line in Coconut source)
                x = _coconut_match_set_name_x  #328 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #328 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Fold((def ((i, m), x) => (i + 1, Just(i) if not m `isinstance` Just and pred(x) else m)), (0, nothing), .[1])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #328 (line in Coconut source)
            if _coconut_match_check_6 is False:  #328 (line in Coconut source)
                raise _coconut_FunctionMatchError('Fold((def ((i, m), x) => (i + 1, Just(i) if not m `isinstance` Just and pred(x) else m)), (0, nothing), .[1])', _coconut_match_args)  #328 (line in Coconut source)
            return (i + 1, Just(i) if not (isinstance)(m, Just) and pred(x) else m)  #328 (line in Coconut source)

    return Fold((((lambda _coconut_lambda_arg_0, x: ([((i + 1, Just(i) if not (isinstance)(m, Just) and pred(x) else m)) for [i, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)), (0, nothing), _coconut.operator.itemgetter((1)))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #324 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def elemIndex(x: T.Any) -> Fold[T.Any, Maybe[int]]:  #331 (line in Coconut source)
    """
    elemIndex :: Eq a => a -> Fold a (Maybe Int)
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(findIndex)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #331 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def index(i: int) -> Fold[T.Any, Maybe[T.Any]]:  #338 (line in Coconut source)
    """
    index :: Int -> Fold a (Maybe a)
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(drop)(i, head)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #338 (line in Coconut source)


genericIndex = index  #345 (line in Coconut source)

#: list :: Fold a [a]
list: Fold[T.Any, T.List[T.Any]] = Fold(_push, (), _pushed)  #348 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #348 (line in Coconut source)

#: revList :: Fold a [a]
revList: Fold[T.Any, T.List[T.Any]] = (fmap)(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), list)  #351 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #351 (line in Coconut source)

#: nub :: Ord a => Fold a [a]
nub: Fold[T.Any, T.List[T.Any]] = (fmap)(_coconut_base_compose(dict.fromkeys, (_list, 0, False)), list)  #354 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #354 (line in Coconut source)

#: eqNub :: Eq a => Fold a [a]
#: -- nub for elements that aren't hashable
eqNub: Fold[T.Any, T.List[T.Any]] = Fold(lambda acc, x: acc if x in acc else (*acc, x), (), _list)  #358 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #358 (line in Coconut source)

#: set :: Ord a => Fold a (Set a)
set: Fold[T.Any, T.FrozenSet[T.Any]] = (fmap)(frozenset, list)  #361 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #361 (line in Coconut source)

hashSet = set  #363 (line in Coconut source)

#: map :: Ord a => Fold (a, b) (Map a b)
map: Fold[T.Any, T.Any] = (fmap)(_dict, list)  #366 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #366 (line in Coconut source)

hashMap = map  #368 (line in Coconut source)

#: vector :: Fold a (Vector a)
vector: Fold[T.Any, T.Tuple[T.Any, ...]] = (fmap)(tuple, list)  #371 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #371 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def groupBy(key: _coconut.typing.Callable[[T.Any], T.Any], f: Fold[T.Any, T.Any]) -> Fold[T.Any, T.Mapping[T.Any, T.Any]]:  #374 (line in Coconut source)
    """
    groupBy :: Ord k => (a -> k) -> Fold a b -> Fold a (Map k b)
    -- runs f on the elements with each key
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(premap)(lambda x: (key(x), x), foldByKeyMap(f))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #374 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def foldByKeyMap(f: Fold[T.Any, T.Any]) -> Fold[T.Any, T.Any]:  #382 (line in Coconut source)
    """
    foldByKeyMap :: Ord k => Fold a b -> Fold (k, a) (Map k b)
    -- runs f on the values with each key
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda pairs: _coconut_frozendict({key: fold(f, vals) for key, vals in collectby(_coconut.operator.itemgetter((0)), pairs, value_func=_coconut.operator.itemgetter((1))).items()}), list)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldByKeyMap)  #382 (line in Coconut source)


foldByKeyHashMap = foldByKeyMap  #390 (line in Coconut source)


# Folds with effects:


def mapM_(func: _coconut.typing.Callable[[T.Any], T.Any]) -> FoldM[T.Any, Unit]:  #396 (line in Coconut source)
    """
    mapM_ :: Monad m => (a -> m ()) -> FoldM m a ()
    """  #399 (line in Coconut source)
    return FoldM(lambda _, x: func(x), pure(()), lambda _: pure(()))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #396 (line in Coconut source)


def sink(func: _coconut.typing.Callable[[T.Any], T.Any]) -> FoldM[T.Any, T.Any]:  #403 (line in Coconut source)
    """
    sink :: (Monoid w, Monad m) => (a -> m w) -> FoldM m a w
    """  #406 (line in Coconut source)
    return FoldM(lambda acc, x: (fmap)(lambda w: (mappend)(acc, w), func(x)), pure(mempty), pure)  #407 (line in Coconut source)


#: random :: FoldM IO a (Maybe a)
#: -- a random element, each being equally likely
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sink)  #403 (line in Coconut source)


if TYPE_CHECKING:  #412 (line in Coconut source)
    _coconut_lambda_7 = (lambda _coconut_lambda_arg_0, x: ([((fmap)(lambda i: (n + 1, Just(x) if i == 0 else m), randomRIO((0, n)))) for [n, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #413 (line in Coconut source)
else:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #412 (line in Coconut source)
    def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #412 (line in Coconut source)
        _coconut_match_check_7 = False  #412 (line in Coconut source)
        if TYPE_CHECKING:  #412 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #412 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #412 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #412 (line in Coconut source)
            n = _coconut_sentinel  #412 (line in Coconut source)
            m = _coconut_sentinel  #412 (line in Coconut source)
            x = _coconut_sentinel  #412 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #412 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #412 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #412 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_args[0]  #412 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #412 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #412 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_11[0]  #412 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_11[1]  #412 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #412 (line in Coconut source)
                if not _coconut_match_kwargs:  #412 (line in Coconut source)
                    _coconut_match_check_7 = True  #412 (line in Coconut source)
        if _coconut_match_check_7:  #412 (line in Coconut source)
            n = _coconut_match_set_name_n  #412 (line in Coconut source)
            m = _coconut_match_set_name_m  #412 (line in Coconut source)
            x = _coconut_match_set_name_x  #412 (line in Coconut source)
        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #412 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((n, m), x) => randomRIO((0, n)) |> fmap$(i => (n + 1, Just(x) if i == 0 else m))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #412 (line in Coconut source)
        if _coconut_match_check_7 is False:  #412 (line in Coconut source)
            raise _coconut_FunctionMatchError('(def ((n, m), x) => randomRIO((0, n)) |> fmap$(i => (n + 1, Just(x) if i == 0 else m))),', _coconut_match_args)  #412 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda i: (n + 1, Just(x) if i == 0 else m), randomRIO((0, n)))  #413 (line in Coconut source)

if TYPE_CHECKING:  #412 (line in Coconut source)
    _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(IO.__pure__(m)) for [_coconut_wildcard, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #415 (line in Coconut source)
else:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #412 (line in Coconut source)
    def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #412 (line in Coconut source)
        _coconut_match_check_8 = False  #412 (line in Coconut source)
        if TYPE_CHECKING:  #412 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #412 (line in Coconut source)
            m = _coconut_sentinel  #412 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #415 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #412 (line in Coconut source)
        if _coconut_match_args_len == 1:  #412 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_args[0]  #412 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #412 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_13[1]  #412 (line in Coconut source)
                if not _coconut_match_kwargs:  #412 (line in Coconut source)
                    _coconut_match_check_8 = True  #412 (line in Coconut source)
        if _coconut_match_check_8:  #412 (line in Coconut source)
            m = _coconut_match_set_name_m  #412 (line in Coconut source)
        if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #412 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((_, m)) => IO.__pure__(m)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #412 (line in Coconut source)
        if _coconut_match_check_8 is False:  #412 (line in Coconut source)
            raise _coconut_FunctionMatchError('(def ((_, m)) => IO.__pure__(m)),', _coconut_match_args)  #412 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(m)  #415 (line in Coconut source)

random: FoldM[T.Any, Maybe[T.Any]] = FoldM(  #412 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0, x: ([((fmap)(lambda i: (n + 1, Just(x) if i == 0 else m), randomRIO((0, n)))) for [n, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7)),  #413 (line in Coconut source)
    pure((0, nothing)),  #414 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(IO.__pure__(m)) for [_coconut_wildcard, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8)))  #415 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #412 (line in Coconut source)


def randomN(n: int) -> FoldM[T.Any, Maybe[T.List[T.Any]]]:  #419 (line in Coconut source)
    """
    randomN :: Vector v a => Int -> FoldM IO a (Maybe (v a))
    -- n random elements (reservoir sampling), if there are that many
    """  #423 (line in Coconut source)
    @_coconut_tco  #424 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #424 (line in Coconut source)
    def _coconut_where_step_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #424 (line in Coconut source)
        _coconut_match_check_9 = False  #425 (line in Coconut source)
        if TYPE_CHECKING:  #425 (line in Coconut source)
            _coconut_match_set_name_seen = _coconut_sentinel  #425 (line in Coconut source)
            _coconut_match_set_name_kept = _coconut_sentinel  #425 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #425 (line in Coconut source)
            seen = _coconut_sentinel  #425 (line in Coconut source)
            kept = _coconut_sentinel  #425 (line in Coconut source)
            x = _coconut_sentinel  #425 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #425 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #425 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #425 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_args[0]  #425 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #425 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #425 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_14[0]  #425 (line in Coconut source)
                _coconut_match_set_name_kept = _coconut_match_temp_14[1]  #425 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_15  #425 (line in Coconut source)
                if not _coconut_match_kwargs:  #425 (line in Coconut source)
                    _coconut_match_check_9 = True  #425 (line in Coconut source)
        if _coconut_match_check_9:  #425 (line in Coconut source)
            seen = _coconut_match_set_name_seen  #425 (line in Coconut source)
            kept = _coconut_match_set_name_kept  #425 (line in Coconut source)
            x = _coconut_match_set_name_x  #425 (line in Coconut source)
        if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #425 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((seen, kept), x) = (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #425 (line in Coconut source)
        if _coconut_match_check_9 is False:  #425 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((seen, kept), x) = (', _coconut_match_args)  #425 (line in Coconut source)

        if seen < n:  #426 (line in Coconut source)
            return _coconut_tail_call_of(pure)((seen + 1, (*kept, x)))  #426 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda i: (seen + 1, (*kept[:i], x, *kept[i + 1:]) if i < n else kept), randomRIO((0, seen)))  #427 (line in Coconut source)


# Working with folds:


    if TYPE_CHECKING:  #425 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_0)  # type: ignore  #425 (line in Coconut source)
        def _coconut_where_step_0(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #425 (line in Coconut source)


    if TYPE_CHECKING:  #434 (line in Coconut source)
        _coconut_lambda_9 = (lambda _coconut_lambda_arg_0: ([(IO.__pure__(Just(_list(chosen)) if len(chosen) == n else nothing)) for [_coconut_wildcard, chosen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #434 (line in Coconut source)
    else:  #434 (line in Coconut source)
        @_coconut_tco  #434 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #434 (line in Coconut source)
        def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #434 (line in Coconut source)
            _coconut_match_check_10 = False  #434 (line in Coconut source)
            if TYPE_CHECKING:  #434 (line in Coconut source)
                _coconut_match_set_name_chosen = _coconut_sentinel  #434 (line in Coconut source)
                chosen = _coconut_sentinel  #434 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #434 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #434 (line in Coconut source)
            if _coconut_match_args_len == 1:  #434 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #434 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #434 (line in Coconut source)
                    _coconut_match_set_name_chosen = _coconut_match_temp_16[1]  #434 (line in Coconut source)
                    if not _coconut_match_kwargs:  #434 (line in Coconut source)
                        _coconut_match_check_10 = True  #434 (line in Coconut source)
            if _coconut_match_check_10:  #434 (line in Coconut source)
                chosen = _coconut_match_set_name_chosen  #434 (line in Coconut source)
            if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #434 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'FoldM(step, pure((0, ())), (def ((_, chosen)) => IO.__pure__(Just(_list(chosen)) if len(chosen) == n else nothing))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #434 (line in Coconut source)
            if _coconut_match_check_10 is False:  #434 (line in Coconut source)
                raise _coconut_FunctionMatchError('FoldM(step, pure((0, ())), (def ((_, chosen)) => IO.__pure__(Just(_list(chosen)) if len(chosen) == n else nothing))) where:', _coconut_match_args)  #434 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(Just(_list(chosen)) if len(chosen) == n else nothing)  #434 (line in Coconut source)

    return FoldM(_coconut_where_step_0, pure((0, ())), (((lambda _coconut_lambda_arg_0: ([(IO.__pure__(Just(_list(chosen)) if len(chosen) == n else nothing)) for [_coconut_wildcard, chosen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_9)))  #424 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomN)  #419 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def purely(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], f: Fold[T.Any, T.Any]) -> T.Any:  #434 (line in Coconut source)
    """
    purely :: (forall x. (x -> a -> x) -> x -> (x -> b) -> r) -> Fold a b -> r
    -- for functions that take the parts of a fold:
    --  purely((*parts) => Pipes.Prelude.fold(*parts, producer), L.sum)
    """  #439 (line in Coconut source)
    return _coconut_tail_call_of(func)(f.step, f.begin, f.done)  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purely)  #434 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def purely_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: Fold[T.Any, T.Any]) -> T.Any:  #443 (line in Coconut source)
    """
    purely_ :: (forall x. (x -> a -> x) -> x -> x) -> Fold a b -> b
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of(f.done)(func(f.step, f.begin))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purely_)  #443 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def impurely(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> T.Any:  #450 (line in Coconut source)
    """
    impurely :: (forall x. (x -> a -> m x) -> m x -> (x -> m b) -> r) -> FoldM m a b -> r
    """  #453 (line in Coconut source)
    return _coconut_tail_call_of(func)(f.step, f.begin, f.done)  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impurely)  #450 (line in Coconut source)


@_coconut_tco  #457 (line in Coconut source)
def impurely_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> T.Any:  #457 (line in Coconut source)
    """
    impurely_ :: Monad m => (forall x. (x -> a -> m x) -> m x -> m x) -> FoldM m a b -> m b
    """  #460 (line in Coconut source)
    return _coconut_tail_call_of((bind))(func(f.step, f.begin), f.done)  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impurely_)  #457 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #464 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #464 (line in Coconut source)

def generalize(f: Fold[_coconut_typevar_A_9, _coconut_typevar_B_4]) -> FoldM[_coconut_typevar_A_9, _coconut_typevar_B_4]:  #464 (line in Coconut source)
    """
    generalize :: Monad m => Fold a b -> FoldM m a b
    """  #467 (line in Coconut source)
    return FoldM(_coconut_base_compose(f.step, (pure, 0, False)), pure(f.begin), _coconut_base_compose(f.done, (pure, 0, False)))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generalize)  #464 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #471 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #471 (line in Coconut source)

def simplify(f: FoldM[_coconut_typevar_A_10, _coconut_typevar_B_5]) -> Fold[_coconut_typevar_A_10, _coconut_typevar_B_5]:  #471 (line in Coconut source)
    """
    simplify :: FoldM Identity a b -> Fold a b
    """  #474 (line in Coconut source)
    return Fold(_coconut_base_compose(f.step, (_identity, 0, False)), _identity(f.begin), _coconut_base_compose(f.done, (_identity, 0, False)))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplify)  #471 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def _identity(m: T.Any) -> T.Any:  #478 (line in Coconut source)
    if (isinstance)(m, Identity):  #478 (line in Coconut source)
        return _coconut_tail_call_of(runIdentity)(m)  #478 (line in Coconut source)
    return m.val  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identity)  #478 (line in Coconut source)


def hoists(func: _coconut.typing.Callable[[T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #481 (line in Coconut source)
    """
    hoists :: (forall x. m x -> n x) -> FoldM m a b -> FoldM n a b
    """  #484 (line in Coconut source)
    return FoldM(_coconut_base_compose(f.step, (func, 0, False)), func(f.begin), _coconut_base_compose(f.done, (func, 0, False)))  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoists)  #481 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def lifts(f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #488 (line in Coconut source)
    """
    lifts :: (Monad m, MonadTrans t) => FoldM m a b -> FoldM (t m) a b
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(hoists)(lift, f)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lifts)  #488 (line in Coconut source)


def duplicateM(f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #495 (line in Coconut source)
    """
    duplicateM :: Applicative m => FoldM m a b -> FoldM m a (FoldM m a b)
    -- a fold that gives a fold to go on with
    """  #499 (line in Coconut source)
    return FoldM(f.step, f.begin, lambda x: pure(FoldM(f.step, pure(x), f.done)))  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(duplicateM)  #495 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #503 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #503 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #503 (line in Coconut source)

def premap(func: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_6], f: Fold[_coconut_typevar_B_6, _coconut_typevar_R_0]) -> Fold[_coconut_typevar_A_11, _coconut_typevar_R_0]:  #503 (line in Coconut source)
    """
    premap :: (a -> b) -> Fold b r -> Fold a r
    -- fold(premap(func, f), xs) == fold(f, map(func, xs))
    """  #507 (line in Coconut source)
    return Fold(lambda acc, x: f.step(acc, func(x)), f.begin, f.done)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(premap)  #503 (line in Coconut source)


def premapM(func: _coconut.typing.Callable[[T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #511 (line in Coconut source)
    """
    premapM :: Monad m => (a -> m b) -> FoldM m b r -> FoldM m a r
    """  #514 (line in Coconut source)
    return FoldM(lambda acc, x: (bind)(func(x), _coconut_partial(f.step, acc)), f.begin, f.done)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(premapM)  #511 (line in Coconut source)


def postmapM(func: _coconut.typing.Callable[[T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #518 (line in Coconut source)
    """
    postmapM :: Monad m => (a -> m r) -> FoldM m x a -> FoldM m x r
    """  #521 (line in Coconut source)
    return FoldM(f.step, f.begin, lambda x: (bind)(f.done(x), func))  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postmapM)  #518 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #525 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #525 (line in Coconut source)

def prefilter(pred: _coconut.typing.Callable[[_coconut_typevar_A_12], bool], f: Fold[_coconut_typevar_A_12, _coconut_typevar_R_1]) -> Fold[_coconut_typevar_A_12, _coconut_typevar_R_1]:  #525 (line in Coconut source)
    """
    prefilter :: (a -> Bool) -> Fold a r -> Fold a r
    """  #528 (line in Coconut source)
    return Fold(lambda acc, x: f.step(acc, x) if pred(x) else acc, f.begin, f.done)  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefilter)  #525 (line in Coconut source)


def prefilterM(pred: _coconut.typing.Callable[[T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #532 (line in Coconut source)
    """
    prefilterM :: Monad m => (a -> m Bool) -> FoldM m a r -> FoldM m a r
    """  #535 (line in Coconut source)
    return FoldM(lambda acc, x: (bind)(pred(x), (lambda ok: f.step(acc, x) if ok else pure(acc))), f.begin, f.done)  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefilterM)  #532 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #539 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #539 (line in Coconut source)

def predropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_13], bool], f: Fold[_coconut_typevar_A_13, _coconut_typevar_R_2]) -> Fold[_coconut_typevar_A_13, _coconut_typevar_R_2]:  #539 (line in Coconut source)
    """
    predropWhile :: (a -> Bool) -> Fold a r -> Fold a r
    -- ignores elements until one doesn't satisfy pred
    """  #543 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #544 (line in Coconut source)
    def _coconut_where_step_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #544 (line in Coconut source)
        _coconut_match_check_11 = False  #545 (line in Coconut source)
        if TYPE_CHECKING:  #545 (line in Coconut source)
            _coconut_match_set_name_dropping = _coconut_sentinel  #545 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #545 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #545 (line in Coconut source)
            dropping = _coconut_sentinel  #545 (line in Coconut source)
            acc = _coconut_sentinel  #545 (line in Coconut source)
            x = _coconut_sentinel  #545 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #545 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #545 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #545 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_args[0]  #545 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #545 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #545 (line in Coconut source)
                _coconut_match_set_name_dropping = _coconut_match_temp_17[0]  #545 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_17[1]  #545 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_18  #545 (line in Coconut source)
                if not _coconut_match_kwargs:  #545 (line in Coconut source)
                    _coconut_match_check_11 = True  #545 (line in Coconut source)
        if _coconut_match_check_11:  #545 (line in Coconut source)
            dropping = _coconut_match_set_name_dropping  #545 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #545 (line in Coconut source)
            x = _coconut_match_set_name_x  #545 (line in Coconut source)
        if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #545 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((dropping, acc), x) = (True, acc) if dropping and pred(x) else (False, f.step(acc, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #545 (line in Coconut source)
        if _coconut_match_check_11 is False:  #545 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((dropping, acc), x) = (True, acc) if dropping and pred(x) else (False, f.step(acc, x))', _coconut_match_args)  #545 (line in Coconut source)

        return (True, acc) if dropping and pred(x) else (False, f.step(acc, x))  #545 (line in Coconut source)


    if TYPE_CHECKING:  #545 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_1)  # type: ignore  #545 (line in Coconut source)
        def _coconut_where_step_1(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #545 (line in Coconut source)


    if TYPE_CHECKING:  #548 (line in Coconut source)
        _coconut_lambda_10 = (lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #548 (line in Coconut source)
    else:  #548 (line in Coconut source)
        @_coconut_tco  #548 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #548 (line in Coconut source)
        def _coconut_lambda_10(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #548 (line in Coconut source)
            _coconut_match_check_12 = False  #548 (line in Coconut source)
            if TYPE_CHECKING:  #548 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #548 (line in Coconut source)
                acc = _coconut_sentinel  #548 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #548 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #548 (line in Coconut source)
            if _coconut_match_args_len == 1:  #548 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #548 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 2):  #548 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_19[1]  #548 (line in Coconut source)
                    if not _coconut_match_kwargs:  #548 (line in Coconut source)
                        _coconut_match_check_12 = True  #548 (line in Coconut source)
            if _coconut_match_check_12:  #548 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #548 (line in Coconut source)
            if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #548 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Fold(step, (True, f.begin), (def ((_, acc)) => f.done(acc))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #548 (line in Coconut source)
            if _coconut_match_check_12 is False:  #548 (line in Coconut source)
                raise _coconut_FunctionMatchError('Fold(step, (True, f.begin), (def ((_, acc)) => f.done(acc))) where:', _coconut_match_args)  #548 (line in Coconut source)
            return _coconut_tail_call_of(f.done)(acc)  #548 (line in Coconut source)

    return Fold(_coconut_where_step_1, (True, f.begin), (((lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_10)))  #544 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(predropWhile)  #539 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #548 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #548 (line in Coconut source)

def drop(n: int, f: Fold[_coconut_typevar_A_14, _coconut_typevar_R_3]) -> Fold[_coconut_typevar_A_14, _coconut_typevar_R_3]:  #548 (line in Coconut source)
    """
    drop :: Natural -> Fold a b -> Fold a b
    -- ignores the first n elements
    """  #552 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #553 (line in Coconut source)
    def _coconut_where_step_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #553 (line in Coconut source)
        _coconut_match_check_13 = False  #554 (line in Coconut source)
        if TYPE_CHECKING:  #554 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #554 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #554 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #554 (line in Coconut source)
            left = _coconut_sentinel  #554 (line in Coconut source)
            acc = _coconut_sentinel  #554 (line in Coconut source)
            x = _coconut_sentinel  #554 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #554 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #554 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #554 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_args[0]  #554 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #554 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #554 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_20[0]  #554 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_20[1]  #554 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #554 (line in Coconut source)
                if not _coconut_match_kwargs:  #554 (line in Coconut source)
                    _coconut_match_check_13 = True  #554 (line in Coconut source)
        if _coconut_match_check_13:  #554 (line in Coconut source)
            left = _coconut_match_set_name_left  #554 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #554 (line in Coconut source)
            x = _coconut_match_set_name_x  #554 (line in Coconut source)
        if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #554 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((left, acc), x) = (left - 1, acc) if left > 0 else (0, f.step(acc, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #554 (line in Coconut source)
        if _coconut_match_check_13 is False:  #554 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((left, acc), x) = (left - 1, acc) if left > 0 else (0, f.step(acc, x))', _coconut_match_args)  #554 (line in Coconut source)

        return (left - 1, acc) if left > 0 else (0, f.step(acc, x))  #554 (line in Coconut source)


    if TYPE_CHECKING:  #554 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_2)  # type: ignore  #554 (line in Coconut source)
        def _coconut_where_step_2(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #554 (line in Coconut source)


    if TYPE_CHECKING:  #557 (line in Coconut source)
        _coconut_lambda_11 = (lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #557 (line in Coconut source)
    else:  #557 (line in Coconut source)
        @_coconut_tco  #557 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #557 (line in Coconut source)
        def _coconut_lambda_11(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #557 (line in Coconut source)
            _coconut_match_check_14 = False  #557 (line in Coconut source)
            if TYPE_CHECKING:  #557 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #557 (line in Coconut source)
                acc = _coconut_sentinel  #557 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #557 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #557 (line in Coconut source)
            if _coconut_match_args_len == 1:  #557 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #557 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 2):  #557 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_22[1]  #557 (line in Coconut source)
                    if not _coconut_match_kwargs:  #557 (line in Coconut source)
                        _coconut_match_check_14 = True  #557 (line in Coconut source)
            if _coconut_match_check_14:  #557 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #557 (line in Coconut source)
            if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #557 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Fold(step, (n, f.begin), (def ((_, acc)) => f.done(acc))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #557 (line in Coconut source)
            if _coconut_match_check_14 is False:  #557 (line in Coconut source)
                raise _coconut_FunctionMatchError('Fold(step, (n, f.begin), (def ((_, acc)) => f.done(acc))) where:', _coconut_match_args)  #557 (line in Coconut source)
            return _coconut_tail_call_of(f.done)(acc)  #557 (line in Coconut source)

    return Fold(_coconut_where_step_2, (n, f.begin), (((lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_11)))  #553 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #548 (line in Coconut source)


def dropM(n: int, f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #557 (line in Coconut source)
    """
    dropM :: Monad m => Natural -> FoldM m a b -> FoldM m a b
    """  #560 (line in Coconut source)
    @_coconut_tco  #561 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #561 (line in Coconut source)
    def _coconut_where_step_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #561 (line in Coconut source)
        _coconut_match_check_15 = False  #562 (line in Coconut source)
        if TYPE_CHECKING:  #562 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #562 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #562 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #562 (line in Coconut source)
            left = _coconut_sentinel  #562 (line in Coconut source)
            acc = _coconut_sentinel  #562 (line in Coconut source)
            x = _coconut_sentinel  #562 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #562 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #562 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #562 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_args[0]  #562 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #562 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 2):  #562 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_23[0]  #562 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_23[1]  #562 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #562 (line in Coconut source)
                if not _coconut_match_kwargs:  #562 (line in Coconut source)
                    _coconut_match_check_15 = True  #562 (line in Coconut source)
        if _coconut_match_check_15:  #562 (line in Coconut source)
            left = _coconut_match_set_name_left  #562 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #562 (line in Coconut source)
            x = _coconut_match_set_name_x  #562 (line in Coconut source)
        if _coconut_match_check_15 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #562 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((left, acc), x) =\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #562 (line in Coconut source)
        if _coconut_match_check_15 is False:  #562 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((left, acc), x) =', _coconut_match_args)  #562 (line in Coconut source)

        if left > 0:  #563 (line in Coconut source)
            return _coconut_tail_call_of(pure)((left - 1, acc))  #563 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda new: (0, new), f.step(acc, x))  #563 (line in Coconut source)


    if TYPE_CHECKING:  #562 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_3)  # type: ignore  #562 (line in Coconut source)
        def _coconut_where_step_3(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #562 (line in Coconut source)


    if TYPE_CHECKING:  #566 (line in Coconut source)
        _coconut_lambda_12 = (lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #566 (line in Coconut source)
    else:  #566 (line in Coconut source)
        @_coconut_tco  #566 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #566 (line in Coconut source)
        def _coconut_lambda_12(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #566 (line in Coconut source)
            _coconut_match_check_16 = False  #566 (line in Coconut source)
            if TYPE_CHECKING:  #566 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #566 (line in Coconut source)
                acc = _coconut_sentinel  #566 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #566 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #566 (line in Coconut source)
            if _coconut_match_args_len == 1:  #566 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #566 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 2):  #566 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_25[1]  #566 (line in Coconut source)
                    if not _coconut_match_kwargs:  #566 (line in Coconut source)
                        _coconut_match_check_16 = True  #566 (line in Coconut source)
            if _coconut_match_check_16:  #566 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #566 (line in Coconut source)
            if _coconut_match_check_16 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #566 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'FoldM(step, f.begin |> fmap$(acc => (n, acc)), (def ((_, acc)) => f.done(acc))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #566 (line in Coconut source)
            if _coconut_match_check_16 is False:  #566 (line in Coconut source)
                raise _coconut_FunctionMatchError('FoldM(step, f.begin |> fmap$(acc => (n, acc)), (def ((_, acc)) => f.done(acc))) where:', _coconut_match_args)  #566 (line in Coconut source)
            return _coconut_tail_call_of(f.done)(acc)  #566 (line in Coconut source)

    return FoldM(_coconut_where_step_3, (fmap)(lambda acc: (n, acc), f.begin), (((lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_12)))  #561 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropM)  #557 (line in Coconut source)


def either(f: Fold[T.Any, T.Any], g: Fold[T.Any, T.Any]) -> Fold[Either[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #566 (line in Coconut source)
    """
    either :: Fold a1 b1 -> Fold a2 b2 -> Fold (Either a1 a2) (b1, b2)
    -- f for what's in the Lefts, and g for what's in the Rights
    """  #570 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, e')  #571 (line in Coconut source)
    def _coconut_where_step_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #571 (line in Coconut source)
        _coconut_match_check_17 = False  #572 (line in Coconut source)
        if TYPE_CHECKING:  #572 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #572 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #572 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #572 (line in Coconut source)
            x = _coconut_sentinel  #572 (line in Coconut source)
            y = _coconut_sentinel  #572 (line in Coconut source)
            e = _coconut_sentinel  #572 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #572 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #572 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #572 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_args[0]  #572 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #572 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 2):  #572 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26[0]  #572 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_26[1]  #572 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_27  #572 (line in Coconut source)
                if not _coconut_match_kwargs:  #572 (line in Coconut source)
                    _coconut_match_check_17 = True  #572 (line in Coconut source)
        if _coconut_match_check_17:  #572 (line in Coconut source)
            x = _coconut_match_set_name_x  #572 (line in Coconut source)
            y = _coconut_match_set_name_y  #572 (line in Coconut source)
            e = _coconut_match_set_name_e  #572 (line in Coconut source)
        if _coconut_match_check_17 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #572 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((x, y), e) = (f.step(x, e.x), y) if e `isinstance` Left else (x, g.step(y, e.x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #572 (line in Coconut source)
        if _coconut_match_check_17 is False:  #572 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((x, y), e) = (f.step(x, e.x), y) if e `isinstance` Left else (x, g.step(y, e.x))', _coconut_match_args)  #572 (line in Coconut source)

        return (f.step(x, e.x), y) if (isinstance)(e, Left) else (x, g.step(y, e.x))  #572 (line in Coconut source)


    if TYPE_CHECKING:  #572 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_4)  # type: ignore  #572 (line in Coconut source)
        def _coconut_where_step_4(_coconut_match_arg_0: _coconut.typing.Any, /, e: _coconut.typing.Any): ...  #572 (line in Coconut source)


    if TYPE_CHECKING:  #575 (line in Coconut source)
        _coconut_lambda_13 = (lambda _coconut_lambda_arg_0: ([((f.done(x), g.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #575 (line in Coconut source)
    else:  #575 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #575 (line in Coconut source)
        def _coconut_lambda_13(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #575 (line in Coconut source)
            _coconut_match_check_18 = False  #575 (line in Coconut source)
            if TYPE_CHECKING:  #575 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #575 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #575 (line in Coconut source)
                x = _coconut_sentinel  #575 (line in Coconut source)
                y = _coconut_sentinel  #575 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #575 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #575 (line in Coconut source)
            if _coconut_match_args_len == 1:  #575 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #575 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 2):  #575 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28[0]  #575 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_28[1]  #575 (line in Coconut source)
                    if not _coconut_match_kwargs:  #575 (line in Coconut source)
                        _coconut_match_check_18 = True  #575 (line in Coconut source)
            if _coconut_match_check_18:  #575 (line in Coconut source)
                x = _coconut_match_set_name_x  #575 (line in Coconut source)
                y = _coconut_match_set_name_y  #575 (line in Coconut source)
            if _coconut_match_check_18 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #575 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Fold(step, (f.begin, g.begin), (def ((x, y)) => (f.done(x), g.done(y)))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #575 (line in Coconut source)
            if _coconut_match_check_18 is False:  #575 (line in Coconut source)
                raise _coconut_FunctionMatchError('Fold(step, (f.begin, g.begin), (def ((x, y)) => (f.done(x), g.done(y)))) where:', _coconut_match_args)  #575 (line in Coconut source)
            return (f.done(x), g.done(y))  #575 (line in Coconut source)

    return Fold(_coconut_where_step_4, (f.begin, g.begin), (((lambda _coconut_lambda_arg_0: ([((f.done(x), g.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_13)))  #571 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(either)  #566 (line in Coconut source)


def eitherM(f: FoldM[T.Any, T.Any], g: FoldM[T.Any, T.Any]) -> FoldM[Either[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #575 (line in Coconut source)
    """
    eitherM :: Monad m => FoldM m a1 b1 -> FoldM m a2 b2 -> FoldM m (Either a1 a2) (b1, b2)
    """  #578 (line in Coconut source)
    @_coconut_tco  #579 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, e')  #579 (line in Coconut source)
    def _coconut_where_step_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #579 (line in Coconut source)
        _coconut_match_check_19 = False  #580 (line in Coconut source)
        if TYPE_CHECKING:  #580 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #580 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #580 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #580 (line in Coconut source)
            x = _coconut_sentinel  #580 (line in Coconut source)
            y = _coconut_sentinel  #580 (line in Coconut source)
            e = _coconut_sentinel  #580 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #580 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #580 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #580 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_args[0]  #580 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #580 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 2):  #580 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_29[0]  #580 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_29[1]  #580 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_30  #580 (line in Coconut source)
                if not _coconut_match_kwargs:  #580 (line in Coconut source)
                    _coconut_match_check_19 = True  #580 (line in Coconut source)
        if _coconut_match_check_19:  #580 (line in Coconut source)
            x = _coconut_match_set_name_x  #580 (line in Coconut source)
            y = _coconut_match_set_name_y  #580 (line in Coconut source)
            e = _coconut_match_set_name_e  #580 (line in Coconut source)
        if _coconut_match_check_19 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #580 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((x, y), e) = (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #580 (line in Coconut source)
        if _coconut_match_check_19 is False:  #580 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((x, y), e) = (', _coconut_match_args)  #580 (line in Coconut source)

        if (isinstance)(e, Left):  #581 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(lambda new: (new, y), f.step(x, e.x))  #581 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda new: (x, new), g.step(y, e.x))  #582 (line in Coconut source)


    if TYPE_CHECKING:  #580 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_5)  # type: ignore  #580 (line in Coconut source)
        def _coconut_where_step_5(_coconut_match_arg_0: _coconut.typing.Any, /, e: _coconut.typing.Any): ...  #580 (line in Coconut source)


    if TYPE_CHECKING:  #586 (line in Coconut source)
        _coconut_lambda_14 = (lambda _coconut_lambda_arg_0: ([(liftA2((_coconut_comma_op), f.done(x), g.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #586 (line in Coconut source)
    else:  #586 (line in Coconut source)
        @_coconut_tco  #586 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #586 (line in Coconut source)
        def _coconut_lambda_14(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #586 (line in Coconut source)
            _coconut_match_check_20 = False  #586 (line in Coconut source)
            if TYPE_CHECKING:  #586 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #586 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #586 (line in Coconut source)
                x = _coconut_sentinel  #586 (line in Coconut source)
                y = _coconut_sentinel  #586 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #586 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #586 (line in Coconut source)
            if _coconut_match_args_len == 1:  #586 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #586 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 2):  #586 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31[0]  #586 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_31[1]  #586 (line in Coconut source)
                    if not _coconut_match_kwargs:  #586 (line in Coconut source)
                        _coconut_match_check_20 = True  #586 (line in Coconut source)
            if _coconut_match_check_20:  #586 (line in Coconut source)
                x = _coconut_match_set_name_x  #586 (line in Coconut source)
                y = _coconut_match_set_name_y  #586 (line in Coconut source)
            if _coconut_match_check_20 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #586 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'FoldM(step, liftA2((,), f.begin, g.begin), (def ((x, y)) => liftA2((,), f.done(x), g.done(y)))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #586 (line in Coconut source)
            if _coconut_match_check_20 is False:  #586 (line in Coconut source)
                raise _coconut_FunctionMatchError('FoldM(step, liftA2((,), f.begin, g.begin), (def ((x, y)) => liftA2((,), f.done(x), g.done(y)))) where:', _coconut_match_args)  #586 (line in Coconut source)
            return _coconut_tail_call_of(liftA2)((_coconut_comma_op), f.done(x), g.done(y))  #586 (line in Coconut source)

    return FoldM(_coconut_where_step_5, liftA2((_coconut_comma_op), f.begin, g.begin), (((lambda _coconut_lambda_arg_0: ([(liftA2((_coconut_comma_op), f.done(x), g.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_14)))  #579 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherM)  #575 (line in Coconut source)


def nest(f: Fold[T.Any, T.Any]) -> Fold[T.Any, T.Any]:  #586 (line in Coconut source)
    """
    nest :: Applicative f => Fold a b -> Fold (f a) (f b)
    """  #589 (line in Coconut source)
    return Fold(lambda acc, m: liftA2(f.step, acc, m), pure(f.begin), _coconut_partial(fmap, f.done))  #590 (line in Coconut source)


# Folding over optics:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nest)  #586 (line in Coconut source)


def handles(l: _Optic, f: Fold[T.Any, T.Any]) -> Fold[T.Any, T.Any]:  #596 (line in Coconut source)
    """
    handles :: Handler a b -> Fold b r -> Fold a r
    -- f on the foci of an optic in each element:
    --  fold(handles(_Just, sum), [Just(1), nothing, Just(2)]) == 3
    """  #601 (line in Coconut source)
    return Fold(lambda acc, s: reduce(f.step, toListOf(l, s), acc), f.begin, f.done)  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handles)  #596 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def foldOver(l: _Optic, f: Fold[T.Any, T.Any], s: T.Any) -> T.Any:  #605 (line in Coconut source)
    """
    foldOver :: Handler s a -> Fold a b -> s -> b
    """  #608 (line in Coconut source)
    return _coconut_tail_call_of(fold)(f, toListOf(l, s))  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldOver)  #605 (line in Coconut source)


class EndoM(_coconut.typing.NamedTuple("EndoM", [("appEndoM", '_coconut.typing.Callable[[T.Any], T.Any]')]), Newtype):  #612 (line in Coconut source)
    """
    newtype EndoM m a = EndoM { appEndoM :: a -> m a }
    """  #615 (line in Coconut source)

    __slots__ = ()  #612 (line in Coconut source)
    _coconut_is_data = True  #612 (line in Coconut source)
    __match_args__ = ('appEndoM',)  #612 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #612 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #612 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #612 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #612 (line in Coconut source)
    def __eq__(self, other):  #612 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #612 (line in Coconut source)
    def __hash__(self):  #612 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #612 (line in Coconut source)
    if not TYPE_CHECKING:  #612 (line in Coconut source)
        appEndoM: _coconut.typing.Callable[[T.Any], T.Any]  #612 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #612 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #612 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #612 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #612 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #612 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (appEndoM,) = _coconut.data_field_getters(1)  #612 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #612 (line in Coconut source)

    def __mappend__(self, other: EndoM) -> EndoM:  #617 (line in Coconut source)
        return EndoM(lambda x: (bind)(other.appEndoM(x), self.appEndoM))  #617 (line in Coconut source)


    @staticmethod  #619 (line in Coconut source)
    def __mempty__() -> EndoM:  #620 (line in Coconut source)
        return EndoM(pure)  #620 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('appEndoM',))  #620 (line in Coconut source)

def handlesM(l: _Optic, f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #623 (line in Coconut source)
    """
    handlesM :: Monad m => HandlerM m a b -> FoldM m b r -> FoldM m a r
    """  #626 (line in Coconut source)
    return FoldM(lambda acc, s: foldlM(f.step, acc, toListOf(l, s)), f.begin, f.done)  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handlesM)  #623 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def foldOverM(l: _Optic, f: FoldM[T.Any, T.Any], s: T.Any) -> T.Any:  #630 (line in Coconut source)
    """
    foldOverM :: Monad m => HandlerM m s a -> FoldM m a b -> s -> m b
    """  #633 (line in Coconut source)
    return _coconut_tail_call_of(foldM)(f, toListOf(l, s))  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldOverM)  #630 (line in Coconut source)


__all__ = [  #637 (line in Coconut source)
    "folded",  #638 (line in Coconut source)
    "filtered",  #639 (line in Coconut source)
    "Fold",  #640 (line in Coconut source)
    "FoldM",  #641 (line in Coconut source)
    "fold",  #642 (line in Coconut source)
    "foldM",  #643 (line in Coconut source)
    "scan",  #644 (line in Coconut source)
    "prescan",  #645 (line in Coconut source)
    "postscan",  #646 (line in Coconut source)
    "_Fold1",  #647 (line in Coconut source)
    "mconcat",  #648 (line in Coconut source)
    "foldMap",  #649 (line in Coconut source)
    "head",  #650 (line in Coconut source)
    "last",  #651 (line in Coconut source)
    "lastDef",  #652 (line in Coconut source)
    "lastN",  #653 (line in Coconut source)
    "null",  #654 (line in Coconut source)
    "length",  #655 (line in Coconut source)
    "genericLength",  #656 (line in Coconut source)
    "and_",  #657 (line in Coconut source)
    "or_",  #658 (line in Coconut source)
    "all",  #659 (line in Coconut source)
    "any",  #660 (line in Coconut source)
    "sum",  #661 (line in Coconut source)
    "product",  #662 (line in Coconut source)
    "mean",  #663 (line in Coconut source)
    "variance",  #664 (line in Coconut source)
    "std",  #665 (line in Coconut source)
    "maximum",  #666 (line in Coconut source)
    "minimum",  #667 (line in Coconut source)
    "maximumBy",  #668 (line in Coconut source)
    "minimumBy",  #669 (line in Coconut source)
    "elem",  #670 (line in Coconut source)
    "notElem",  #671 (line in Coconut source)
    "find",  #672 (line in Coconut source)
    "lookup",  #673 (line in Coconut source)
    "findIndex",  #674 (line in Coconut source)
    "elemIndex",  #675 (line in Coconut source)
    "index",  #676 (line in Coconut source)
    "genericIndex",  #677 (line in Coconut source)
    "list",  #678 (line in Coconut source)
    "revList",  #679 (line in Coconut source)
    "nub",  #680 (line in Coconut source)
    "eqNub",  #681 (line in Coconut source)
    "set",  #682 (line in Coconut source)
    "hashSet",  #683 (line in Coconut source)
    "map",  #684 (line in Coconut source)
    "hashMap",  #685 (line in Coconut source)
    "vector",  #686 (line in Coconut source)
    "groupBy",  #687 (line in Coconut source)
    "foldByKeyMap",  #688 (line in Coconut source)
    "foldByKeyHashMap",  #689 (line in Coconut source)
    "mapM_",  #690 (line in Coconut source)
    "sink",  #691 (line in Coconut source)
    "random",  #692 (line in Coconut source)
    "randomN",  #693 (line in Coconut source)
    "purely",  #694 (line in Coconut source)
    "purely_",  #695 (line in Coconut source)
    "impurely",  #696 (line in Coconut source)
    "impurely_",  #697 (line in Coconut source)
    "generalize",  #698 (line in Coconut source)
    "simplify",  #699 (line in Coconut source)
    "hoists",  #700 (line in Coconut source)
    "lifts",  #701 (line in Coconut source)
    "duplicateM",  #702 (line in Coconut source)
    "premap",  #703 (line in Coconut source)
    "premapM",  #704 (line in Coconut source)
    "postmapM",  #705 (line in Coconut source)
    "prefilter",  #706 (line in Coconut source)
    "prefilterM",  #707 (line in Coconut source)
    "predropWhile",  #708 (line in Coconut source)
    "drop",  #709 (line in Coconut source)
    "dropM",  #710 (line in Coconut source)
    "either",  #711 (line in Coconut source)
    "eitherM",  #712 (line in Coconut source)
    "nest",  #713 (line in Coconut source)
    "handles",  #714 (line in Coconut source)
    "foldOver",  #715 (line in Coconut source)
    "EndoM",  #716 (line in Coconut source)
    "handlesM",  #717 (line in Coconut source)
    "foldOverM"]  #718 (line in Coconut source)
