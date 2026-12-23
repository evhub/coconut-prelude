#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8b07fb75

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Control/Foldl/__init__.coco by the Coconut compiler; edit that file rather than this one.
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)
from math import sqrt as _sqrt  #17 (line in Coconut source)

from prelude.base.arithmetic import LiftedNum  #19 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import mappend  #20 (line in Coconut source)
from prelude.base.classes import mempty  #20 (line in Coconut source)
from prelude.base.classes import liftA2  #20 (line in Coconut source)
from prelude.base.foldable import foldlM  #21 (line in Coconut source)
from prelude.base.foldable import toList  #21 (line in Coconut source)
from prelude.base.foldable import _push  #21 (line in Coconut source)
from prelude.base.foldable import _pushed  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.newtype import Newtype  #23 (line in Coconut source)
from prelude.base.types import Unit  #24 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.base.types import gt  #24 (line in Coconut source)
from prelude.Control.Lens.Fold import toListOf  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Lens.Fold import folded  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Lens.Fold import filtered  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Lens.Type import Fold as _Optic  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #27 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #28 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #28 (line in Coconut source)
from prelude.System.Random import randomRIO  #29 (line in Coconut source)


# (this module defines its own versions of these)
_map = map  #33 (line in Coconut source)
_scan = scan  #34 (line in Coconut source)
_list = list  #35 (line in Coconut source)
_dict = frozendict  #36 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #46 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_Fold(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]', 'T.Any', '_coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #39 (line in Coconut source)
        __match_args__ = ('step', 'begin', 'done')  #39 (line in Coconut source)
        def __new__(cls, step: '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]', begin: 'T.Any', done: '_coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def step(self) -> '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def begin(self) -> 'T.Any':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def done(self) -> '_coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_Fold(_coconut.typing.NamedTuple("Fold", [("step", '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]'), ("begin", 'T.Any'), ("done", '_coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class Fold(_coconut_data_fields_Fold[_coconut_typevar_A_0, _coconut_typevar_B_0], LiftedNum, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #39 (line in Coconut source)
    """
    data Fold a b = forall x. Fold (x -> a -> x) x (x -> b)
    -- a left fold: the step, the initial accumulator, and a function that
    --  gets the result from the last one
    """  #44 (line in Coconut source)

    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('step', 'begin', 'done')  #39 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]  #39 (line in Coconut source)
        begin: T.Any  #39 (line in Coconut source)
        done: _coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, begin, done,) = _coconut.data_field_getters(3)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> Fold[_coconut_typevar_A_0, _coconut_typevar_C_0]:  #46 (line in Coconut source)
        return Fold(self.step, self.begin, _coconut_base_compose(self.done, (func, 0, False)))  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    def __pure__(x: T.Any) -> Fold[T.Any, T.Any]:  #49 (line in Coconut source)
        return Fold(lambda _, _x: (), (), const(x))  #49 (line in Coconut source)


    def __ap__(self, other: Fold[_coconut_typevar_A_0, T.Any]) -> Fold[_coconut_typevar_A_0, T.Any]:  #51 (line in Coconut source)
        if TYPE_CHECKING:  #51 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0, a: ([((self.step(x, a), other.step(y, a))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #52 (line in Coconut source)
        else:  #51 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0, a')  #51 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
                _coconut_match_check_0 = False  #51 (line in Coconut source)
                if TYPE_CHECKING:  #51 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #51 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #51 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #51 (line in Coconut source)
                    x = _coconut_sentinel  #51 (line in Coconut source)
                    y = _coconut_sentinel  #51 (line in Coconut source)
                    a = _coconut_sentinel  #51 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #51 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #51 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #51 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #51 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #51 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_0[1]  #51 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_1  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    x = _coconut_match_set_name_x  #51 (line in Coconut source)
                    y = _coconut_match_set_name_y  #51 (line in Coconut source)
                    a = _coconut_match_set_name_a  #51 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #51 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((x, y), a) => (self.step(x, a), other.step(y, a))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)
                if _coconut_match_check_0 is False:  #51 (line in Coconut source)
                    raise _coconut_FunctionMatchError('(def ((x, y), a) => (self.step(x, a), other.step(y, a))),', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)
                return (self.step(x, a), other.step(y, a))  #52 (line in Coconut source)

        if TYPE_CHECKING:  #51 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(T.cast(T.Any, self).done(x)(other.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #54 (line in Coconut source)
        else:  #51 (line in Coconut source)
            @_coconut_tco  #51 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #51 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
                _coconut_match_check_1 = False  #51 (line in Coconut source)
                if TYPE_CHECKING:  #51 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #51 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #51 (line in Coconut source)
                    x = _coconut_sentinel  #51 (line in Coconut source)
                    y = _coconut_sentinel  #51 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #51 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #51 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
                if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #51 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #51 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #51 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_2[1]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_1 = True  #51 (line in Coconut source)
                if _coconut_match_check_1:  #51 (line in Coconut source)
                    x = _coconut_match_set_name_x  #51 (line in Coconut source)
                    y = _coconut_match_set_name_y  #51 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #51 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((x, y)) => T.cast(T.Any, self).done(x)(other.done(y))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)
                if _coconut_match_check_1 is False:  #51 (line in Coconut source)
                    raise _coconut_FunctionMatchError('(def ((x, y)) => T.cast(T.Any, self).done(x)(other.done(y))),', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)
                return _coconut_tail_call_of(T.cast(T.Any, self).done(x))(other.done(y))  #54 (line in Coconut source)

        return Fold(  #51 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0, a: ([((self.step(x, a), other.step(y, a))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #52 (line in Coconut source)
            (self.begin, other.begin),  #53 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(T.cast(T.Any, self).done(x)(other.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #54 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __mappend__(self, other: Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]) -> Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]:  #57 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #57 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def __mempty__() -> Fold[T.Any, T.Any]:  #60 (line in Coconut source)
        return _coconut_tail_call_of(Fold.__pure__)(mempty)  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Fold[T.Any, T.Any]:  #62 (line in Coconut source)
        return _coconut_tail_call_of(premap)(f, fmap(g, self))  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __extract__(self) -> _coconut_typevar_B_0:  #64 (line in Coconut source)
        return _coconut_tail_call_of(self.done)(self.begin)  #64 (line in Coconut source)


    def __duplicate__(self) -> Fold[_coconut_typevar_A_0, Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #66 (line in Coconut source)
        return Fold(self.step, self.begin, lambda x: Fold(self.step, x, self.done))  #66 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'begin', 'done'))  #66 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #69 (line in Coconut source)
if TYPE_CHECKING:  #69 (line in Coconut source)
    class _coconut_data_fields_FoldM(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]', 'T.Any', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #69 (line in Coconut source)
        __match_args__ = ('step', 'begin', 'done')  #69 (line in Coconut source)
        def __new__(cls, step: '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]', begin: 'T.Any', done: '_coconut.typing.Callable[[T.Any], T.Any]') -> 'FoldM[_coconut_typevar_A_1, _coconut.typing.Any]':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def step(self) -> '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def begin(self) -> 'T.Any':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def done(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    class _coconut_data_fields_FoldM(_coconut.typing.NamedTuple("FoldM", [("step", '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]'), ("begin", 'T.Any'), ("done", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #69 (line in Coconut source)
        __slots__ = ()  #69 (line in Coconut source)
class FoldM(_coconut_data_fields_FoldM[_coconut_typevar_A_1, _coconut_typevar_B_1], LiftedNum, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #69 (line in Coconut source)
    """
    data FoldM m a b = forall x. FoldM (x -> a -> m x) (m x) (x -> m b)
    """  #72 (line in Coconut source)

    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('step', 'begin', 'done')  #69 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]  #69 (line in Coconut source)
        begin: T.Any  #69 (line in Coconut source)
        done: _coconut.typing.Callable[[T.Any], T.Any]  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, begin, done,) = _coconut.data_field_getters(3)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_1], T.Any]) -> FoldM[_coconut_typevar_A_1, T.Any]:  #74 (line in Coconut source)
        return FoldM(self.step, self.begin, lambda x: (fmap)(func, self.done(x)))  #75 (line in Coconut source)


    @staticmethod  #77 (line in Coconut source)
    def __pure__(x: T.Any) -> FoldM[T.Any, T.Any]:  #78 (line in Coconut source)
        return FoldM(lambda _, _x: pure(()), pure(()), lambda _: pure(x))  #78 (line in Coconut source)


    def __ap__(self, other: FoldM[_coconut_typevar_A_1, T.Any]) -> FoldM[_coconut_typevar_A_1, T.Any]:  #80 (line in Coconut source)
        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0, a: ([(liftA2((_coconut_comma_op), self.step(x, a), other.step(y, a))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #81 (line in Coconut source)
        else:  #80 (line in Coconut source)
            @_coconut_tco  #80 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0, a')  #80 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
                _coconut_match_check_2 = False  #80 (line in Coconut source)
                if TYPE_CHECKING:  #80 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #80 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #80 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #80 (line in Coconut source)
                    x = _coconut_sentinel  #80 (line in Coconut source)
                    y = _coconut_sentinel  #80 (line in Coconut source)
                    a = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #80 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #80 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #80 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #80 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #80 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #80 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[1]  #80 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_4  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_2 = True  #80 (line in Coconut source)
                if _coconut_match_check_2:  #80 (line in Coconut source)
                    x = _coconut_match_set_name_x  #80 (line in Coconut source)
                    y = _coconut_match_set_name_y  #80 (line in Coconut source)
                    a = _coconut_match_set_name_a  #80 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #80 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((x, y), a) => liftA2((,), self.step(x, a), other.step(y, a))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)
                if _coconut_match_check_2 is False:  #80 (line in Coconut source)
                    raise _coconut_FunctionMatchError('(def ((x, y), a) => liftA2((,), self.step(x, a), other.step(y, a))),', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)
                return _coconut_tail_call_of(liftA2)((_coconut_comma_op), self.step(x, a), other.step(y, a))  #81 (line in Coconut source)

        @_coconut_tco  #80 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #80 (line in Coconut source)
        def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
            _coconut_match_check_3 = False  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #80 (line in Coconut source)
                x = _coconut_sentinel  #80 (line in Coconut source)
                y = _coconut_sentinel  #80 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #80 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #80 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
            if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #80 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #80 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5[0]  #80 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_5[1]  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_3 = True  #80 (line in Coconut source)
            if _coconut_match_check_3:  #80 (line in Coconut source)
                x = _coconut_match_set_name_x  #80 (line in Coconut source)
                y = _coconut_match_set_name_y  #80 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #80 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((x, y)) => liftA2((def (f: T.Any, z) => f(z)), self.done(x), other.done(y))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)
            if _coconut_match_check_3 is False:  #80 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((x, y)) => liftA2((def (f: T.Any, z) => f(z)), self.done(x), other.done(y))),', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)
            @_coconut_tco  #80 (line in Coconut source)
            def _coconut_lambda_4(f: T.Any, z):  #83 (line in Coconut source)
                return _coconut_tail_call_of(f)(z)  #83 (line in Coconut source)
            if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None,  #80 (line in Coconut source)
                lambda: {"T": lambda: T})  #83 (line in Coconut source)



            return _coconut_tail_call_of(liftA2)((_coconut_lambda_4), self.done(x), other.done(y))  #85 (line in Coconut source)

        return FoldM(  #80 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0, a: ([(liftA2((_coconut_comma_op), self.step(x, a), other.step(y, a))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #81 (line in Coconut source)
            liftA2((_coconut_comma_op), self.begin, other.begin),  #82 (line in Coconut source)
            (_coconut_lambda_3))  #83 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __mappend__(self, other: FoldM[_coconut_typevar_A_1, _coconut_typevar_B_1]) -> FoldM[_coconut_typevar_A_1, _coconut_typevar_B_1]:  #86 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #86 (line in Coconut source)


    @staticmethod  #88 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def __mempty__() -> FoldM[T.Any, T.Any]:  #89 (line in Coconut source)
        return _coconut_tail_call_of(FoldM.__pure__)(mempty)  #89 (line in Coconut source)


    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> FoldM[T.Any, T.Any]:  #91 (line in Coconut source)
        return FoldM(lambda x, a: self.step(x, f(a)), self.begin, lambda x: (fmap)(g, self.done(x)))  #92 (line in Coconut source)


# Running folds:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'begin', 'done'))  #92 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #98 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def fold(f: Fold[_coconut_typevar_A_2, _coconut_typevar_B_2], xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut_typevar_B_2:  #98 (line in Coconut source)
    """
    fold :: Foldable f => Fold a b -> f a -> b
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(f.done)(reduce(f.step, toList(xs), f.begin))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def foldM(f: FoldM[T.Any, T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #105 (line in Coconut source)
    """
    foldM :: (Foldable f, Monad m) => FoldM m a b -> f a -> m b
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of((bind))(f.begin, (lambda x: (bind)(foldlM(f.step, x, xs), f.done)))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #105 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #112 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #112 (line in Coconut source)
def scan(f: Fold[_coconut_typevar_A_3, _coconut_typevar_B_3], xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut.typing.Iterable[_coconut_typevar_B_3]:  #112 (line in Coconut source)
    """
    scan :: Fold a b -> [a] -> [b]
    -- the result after each element, starting with none of them (lazily)
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of((_map))(f.done, _scan(f.step, xs, f.begin))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #112 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def prescan(f: Fold[T.Any, T.Any], xs: T.Any) -> T.Any:  #120 (line in Coconut source)
    """
    prescan :: Traversable t => Fold a b -> t a -> t b
    -- the result before each element
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(_along)(f, xs, 0)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prescan)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def postscan(f: Fold[T.Any, T.Any], xs: T.Any) -> T.Any:  #128 (line in Coconut source)
    """
    postscan :: Traversable t => Fold a b -> t a -> t b
    -- the result after each element
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(_along)(f, xs, 1)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postscan)  #128 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def _along(f: Fold[T.Any, T.Any], xs: T.Any, start: int) -> T.Any:  #136 (line in Coconut source)
    from prelude.Control.Lens.Internal import refill  #137 (line in Coconut source)
    from prelude.Control.Lens.Traversal import traversed  #138 (line in Coconut source)
    return _coconut_tail_call_of(refill)(traversed, xs, _coconut_iter_getitem(scan(f, toList(xs)), _coconut.slice(start, None)))  #139 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #136 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #145 (line in Coconut source)

def _Fold1(step: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_A_4], _coconut_typevar_A_4]) -> Fold[_coconut_typevar_A_4, Maybe[_coconut_typevar_A_4]]:  #145 (line in Coconut source)
    """
    _Fold1 :: (a -> a -> a) -> Fold a (Maybe a)
    -- a fold with no initial accumulator, which gives Nothing for no elements
    """  #149 (line in Coconut source)
    return Fold(lambda m, x: Just(step(m.x, x)) if (isinstance)(m, Just) else Just(x), nothing, ident)  #150 (line in Coconut source)


#: mconcat :: Monoid a => Fold a a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_Fold1)  #145 (line in Coconut source)


mconcat: Fold[T.Any, T.Any] = Fold(mappend, mempty, ident)  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)


def foldMap(func: _coconut.typing.Callable[[T.Any], T.Any], done: _coconut.typing.Callable[[T.Any], T.Any]) -> Fold[T.Any, T.Any]:  #157 (line in Coconut source)
    """
    foldMap :: Monoid w => (a -> w) -> (w -> b) -> Fold a b
    """  #160 (line in Coconut source)
    return Fold(lambda acc, x: (mappend)(acc, func(x)), mempty, done)  #161 (line in Coconut source)


#: head :: Fold a (Maybe a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #157 (line in Coconut source)


head: Fold[T.Any, Maybe[T.Any]] = _Fold1(lambda x, _: x)  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)

#: last :: Fold a (Maybe a)
last: Fold[T.Any, Maybe[T.Any]] = _Fold1(lambda _, x: x)  #168 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #171 (line in Coconut source)

def lastDef(default: _coconut_typevar_A_5) -> Fold[_coconut_typevar_A_5, _coconut_typevar_A_5]:  #171 (line in Coconut source)
    """
    lastDef :: a -> Fold a a
    """  #174 (line in Coconut source)
    return Fold(lambda _, x: x, default, ident)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastDef)  #171 (line in Coconut source)


def lastN(n: int) -> Fold[T.Any, T.List[T.Any]]:  #178 (line in Coconut source)
    """
    lastN :: Int -> Fold a [a]
    """  #181 (line in Coconut source)
    return Fold(lambda acc, x: (*acc, x)[-n:] if n > 0 else (), (), _list)  #182 (line in Coconut source)


#: null :: Fold a Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastN)  #178 (line in Coconut source)


null: Fold[T.Any, bool] = Fold(lambda _, _x: False, True, ident)  #186 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #186 (line in Coconut source)

#: length :: Fold a Int
length: Fold[T.Any, int] = Fold(lambda n, _: n + 1, 0, ident)  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)

genericLength = length  #191 (line in Coconut source)

#: and :: Fold Bool Bool
and_: Fold[bool, bool] = Fold(lambda x, y: x and y, True, ident)  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)

#: or :: Fold Bool Bool
or_: Fold[bool, bool] = Fold(lambda x, y: x or y, False, ident)  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #200 (line in Coconut source)

def all(pred: _coconut.typing.Callable[[_coconut_typevar_A_6], bool]) -> Fold[_coconut_typevar_A_6, bool]:  #200 (line in Coconut source)
    """
    all :: (a -> Bool) -> Fold a Bool
    """  #203 (line in Coconut source)
    return Fold(lambda ok, x: ok and pred(x), True, ident)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #200 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #207 (line in Coconut source)

def any(pred: _coconut.typing.Callable[[_coconut_typevar_A_7], bool]) -> Fold[_coconut_typevar_A_7, bool]:  #207 (line in Coconut source)
    """
    any :: (a -> Bool) -> Fold a Bool
    """  #210 (line in Coconut source)
    return Fold(lambda ok, x: ok or pred(x), False, ident)  #211 (line in Coconut source)


#: sum :: Num a => Fold a a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #207 (line in Coconut source)


sum: Fold[T.Any, T.Any] = Fold((_coconut.operator.add), 0, ident)  #215 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #215 (line in Coconut source)

#: product :: Num a => Fold a a
product: Fold[T.Any, T.Any] = Fold((_coconut.operator.mul), 1, ident)  #218 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #218 (line in Coconut source)


@_coconut_match_params('1 _coconut_match_arg_0, x')  #221 (line in Coconut source)
def _next_mean(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #221 (line in Coconut source)
    _coconut_match_check_4 = False  #221 (line in Coconut source)
    if TYPE_CHECKING:  #221 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_sentinel  #221 (line in Coconut source)
        _coconut_match_set_name_m = _coconut_sentinel  #221 (line in Coconut source)
        _coconut_match_set_name_s = _coconut_sentinel  #221 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #221 (line in Coconut source)
        n = _coconut_sentinel  #221 (line in Coconut source)
        m = _coconut_sentinel  #221 (line in Coconut source)
        s = _coconut_sentinel  #221 (line in Coconut source)
        x = _coconut_sentinel  #221 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #221 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #221 (line in Coconut source)
    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #221 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_args[0]  #221 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #221 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 3):  #221 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_6[0]  #221 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_match_temp_6[1]  #221 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_6[2]  #221 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_7  #221 (line in Coconut source)
            if not _coconut_match_kwargs:  #221 (line in Coconut source)
                _coconut_match_check_4 = True  #221 (line in Coconut source)
    if _coconut_match_check_4:  #221 (line in Coconut source)
        n = _coconut_match_set_name_n  #221 (line in Coconut source)
        m = _coconut_match_set_name_m  #221 (line in Coconut source)
        s = _coconut_match_set_name_s  #221 (line in Coconut source)
        x = _coconut_match_set_name_x  #221 (line in Coconut source)
    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #221 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _next_mean((n, m, s), x) = (n + 1, m + d / (n + 1), s + d * d * n / (n + 1)) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #221 (line in Coconut source)
    if _coconut_match_check_4 is False:  #221 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _next_mean((n, m, s), x) = (n + 1, m + d / (n + 1), s + d * d * n / (n + 1)) where:', _coconut_match_args, _coconut_match_kwargs)  #221 (line in Coconut source)

    _coconut_where_d_0 = x - m  #222 (line in Coconut source)


#: mean :: Fractional a => Fold a a
#: -- the numerically stable mean (0 if there are no elements)
    return (n + 1, m + _coconut_where_d_0 / (n + 1), s + _coconut_where_d_0 * _coconut_where_d_0 * n / (n + 1))  #221 (line in Coconut source)

if TYPE_CHECKING:  #221 (line in Coconut source)
    @_coconut_match_signature(_next_mean)  # type: ignore  #221 (line in Coconut source)
    def _next_mean(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #221 (line in Coconut source)


mean: Fold[T.Any, T.Any] = Fold(_next_mean, (0, 0, 0), _coconut.operator.itemgetter((1)))  #227 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #227 (line in Coconut source)

#: variance :: Fractional a => Fold a a
#: -- the population variance
if TYPE_CHECKING:  #231 (line in Coconut source)
    _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(s / n if n else 0) for [n, _coconut_wildcard, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #231 (line in Coconut source)
else:  #231 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #231 (line in Coconut source)
    def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #231 (line in Coconut source)
        _coconut_match_check_5 = False  #231 (line in Coconut source)
        if TYPE_CHECKING:  #231 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #231 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #231 (line in Coconut source)
            n = _coconut_sentinel  #231 (line in Coconut source)
            s = _coconut_sentinel  #231 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #231 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #231 (line in Coconut source)
        if _coconut_match_args_len == 1:  #231 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[0]  #231 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 3):  #231 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_8[0]  #231 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8[2]  #231 (line in Coconut source)
                if not _coconut_match_kwargs:  #231 (line in Coconut source)
                    _coconut_match_check_5 = True  #231 (line in Coconut source)
        if _coconut_match_check_5:  #231 (line in Coconut source)
            n = _coconut_match_set_name_n  #231 (line in Coconut source)
            s = _coconut_match_set_name_s  #231 (line in Coconut source)
        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #231 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'variance: Fold[T.Any, T.Any] = Fold(_next_mean, (0, 0, 0), (def ((n, _, s)) => s / n if n else 0))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #231 (line in Coconut source)
        if _coconut_match_check_5 is False:  #231 (line in Coconut source)
            raise _coconut_FunctionMatchError('variance: Fold[T.Any, T.Any] = Fold(_next_mean, (0, 0, 0), (def ((n, _, s)) => s / n if n else 0))', _coconut_match_args, _coconut_match_kwargs)  #231 (line in Coconut source)
        return s / n if n else 0  #231 (line in Coconut source)

variance: Fold[T.Any, T.Any] = Fold(_next_mean, (0, 0, 0), (((lambda _coconut_lambda_arg_0: ([(s / n if n else 0) for [n, _coconut_wildcard, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)))  #231 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #231 (line in Coconut source)

#: std :: Floating a => Fold a a
#: -- the population standard deviation
std: Fold[T.Any, float] = Fold(variance.step, variance.begin, _coconut_base_compose(variance.done, (_sqrt, 0, False)))  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #235 (line in Coconut source)

#: maximum :: Ord a => Fold a (Maybe a)
maximum: Fold[T.Any, Maybe[T.Any]] = _Fold1(max)  #238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #238 (line in Coconut source)

#: minimum :: Ord a => Fold a (Maybe a)
minimum: Fold[T.Any, Maybe[T.Any]] = _Fold1(min)  #241 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def maximumBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Fold[T.Any, Maybe[T.Any]]:  #244 (line in Coconut source)
    """
    maximumBy :: (a -> a -> Ordering) -> Fold a (Maybe a)
    -- the last one, if there are several
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(_Fold1)(lambda x, y: x if cmp(x, y) == gt else y)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy)  #244 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def minimumBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Fold[T.Any, Maybe[T.Any]]:  #252 (line in Coconut source)
    """
    minimumBy :: (a -> a -> Ordering) -> Fold a (Maybe a)
    -- the first one, if there are several
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(_Fold1)(lambda x, y: y if cmp(x, y) == gt else x)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy)  #252 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def elem(x: T.Any) -> Fold[T.Any, bool]:  #260 (line in Coconut source)
    """
    elem :: Eq a => a -> Fold a Bool
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(any)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #260 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def notElem(x: T.Any) -> Fold[T.Any, bool]:  #267 (line in Coconut source)
    """
    notElem :: Eq a => a -> Fold a Bool
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(all)((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #267 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #274 (line in Coconut source)

def find(pred: _coconut.typing.Callable[[_coconut_typevar_A_8], bool]) -> Fold[_coconut_typevar_A_8, Maybe[_coconut_typevar_A_8]]:  #274 (line in Coconut source)
    """
    find :: (a -> Bool) -> Fold a (Maybe a)
    """  #277 (line in Coconut source)
    return Fold(lambda m, x: Just(x) if not (isinstance)(m, Just) and pred(x) else m, nothing, ident)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def lookup(key: T.Any) -> Fold[(_coconut.typing.Tuple[T.Any, T.Any]), Maybe[T.Any]]:  #281 (line in Coconut source)
    """
    lookup :: Eq a => a -> Fold (a, b) (Maybe b)
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(fmap, _coconut.operator.itemgetter((1))), find(_coconut_base_compose((_coconut.operator.itemgetter((0))), ((_coconut_complex_partial(_coconut.operator.eq, {1: key}, 2, ())), 0, False))))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #281 (line in Coconut source)


def findIndex(pred: _coconut.typing.Callable[[T.Any], bool]) -> Fold[T.Any, Maybe[int]]:  #288 (line in Coconut source)
    """
    findIndex :: (a -> Bool) -> Fold a (Maybe Int)
    """  #291 (line in Coconut source)
    if TYPE_CHECKING:  #292 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0, x: ([((i + 1, Just(i) if not (isinstance)(m, Just) and pred(x) else m)) for [i, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #292 (line in Coconut source)
    else:  #292 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, x')  #292 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)
            _coconut_match_check_6 = False  #292 (line in Coconut source)
            if TYPE_CHECKING:  #292 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #292 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #292 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #292 (line in Coconut source)
                i = _coconut_sentinel  #292 (line in Coconut source)
                m = _coconut_sentinel  #292 (line in Coconut source)
                x = _coconut_sentinel  #292 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #292 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #292 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #292 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #292 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #292 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_9[0]  #292 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_9[1]  #292 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #292 (line in Coconut source)
                    if not _coconut_match_kwargs:  #292 (line in Coconut source)
                        _coconut_match_check_6 = True  #292 (line in Coconut source)
            if _coconut_match_check_6:  #292 (line in Coconut source)
                i = _coconut_match_set_name_i  #292 (line in Coconut source)
                m = _coconut_match_set_name_m  #292 (line in Coconut source)
                x = _coconut_match_set_name_x  #292 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #292 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Fold((def ((i, m), x) => (i + 1, Just(i) if not m `isinstance` Just and pred(x) else m)), (0, nothing), .[1])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #292 (line in Coconut source)
            if _coconut_match_check_6 is False:  #292 (line in Coconut source)
                raise _coconut_FunctionMatchError('Fold((def ((i, m), x) => (i + 1, Just(i) if not m `isinstance` Just and pred(x) else m)), (0, nothing), .[1])', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)
            return (i + 1, Just(i) if not (isinstance)(m, Just) and pred(x) else m)  #292 (line in Coconut source)

    return Fold((((lambda _coconut_lambda_arg_0, x: ([((i + 1, Just(i) if not (isinstance)(m, Just) and pred(x) else m)) for [i, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)), (0, nothing), _coconut.operator.itemgetter((1)))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #288 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def elemIndex(x: T.Any) -> Fold[T.Any, Maybe[int]]:  #295 (line in Coconut source)
    """
    elemIndex :: Eq a => a -> Fold a (Maybe Int)
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(findIndex)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #295 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def index(i: int) -> Fold[T.Any, Maybe[T.Any]]:  #302 (line in Coconut source)
    """
    index :: Int -> Fold a (Maybe a)
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(drop)(i, head)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #302 (line in Coconut source)


genericIndex = index  #309 (line in Coconut source)

#: list :: Fold a [a]
list: Fold[T.Any, T.List[T.Any]] = Fold(_push, (), _pushed)  #312 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #312 (line in Coconut source)

#: revList :: Fold a [a]
revList: Fold[T.Any, T.List[T.Any]] = (fmap)(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), list)  #315 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #315 (line in Coconut source)

#: nub :: Ord a => Fold a [a]
nub: Fold[T.Any, T.List[T.Any]] = (fmap)(_coconut_base_compose(dict.fromkeys, (_list, 0, False)), list)  #318 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #318 (line in Coconut source)

#: eqNub :: Eq a => Fold a [a]
#: -- nub for elements that aren't hashable
eqNub: Fold[T.Any, T.List[T.Any]] = Fold(lambda acc, x: acc if x in acc else (*acc, x), (), _list)  #322 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #322 (line in Coconut source)

#: set :: Ord a => Fold a (Set a)
set: Fold[T.Any, T.FrozenSet[T.Any]] = (fmap)(frozenset, list)  #325 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #325 (line in Coconut source)

hashSet = set  #327 (line in Coconut source)

#: map :: Ord a => Fold (a, b) (Map a b)
map: Fold[T.Any, T.Any] = (fmap)(_dict, list)  #330 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #330 (line in Coconut source)

hashMap = map  #332 (line in Coconut source)

#: vector :: Fold a (Vector a)
vector: Fold[T.Any, T.Tuple[T.Any, ...]] = (fmap)(tuple, list)  #335 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #335 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def groupBy(key: _coconut.typing.Callable[[T.Any], T.Any], f: Fold[T.Any, T.Any]) -> Fold[T.Any, T.Mapping[T.Any, T.Any]]:  #338 (line in Coconut source)
    """
    groupBy :: Ord k => (a -> k) -> Fold a b -> Fold a (Map k b)
    -- runs f on the elements with each key
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(premap)(lambda x: (key(x), x), foldByKeyMap(f))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #338 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def foldByKeyMap(f: Fold[T.Any, T.Any]) -> Fold[T.Any, T.Any]:  #346 (line in Coconut source)
    """
    foldByKeyMap :: Ord k => Fold a b -> Fold (k, a) (Map k b)
    -- runs f on the values with each key
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda pairs: _coconut_frozendict({key: fold(f, vals) for key, vals in collectby(_coconut.operator.itemgetter((0)), pairs, value_func=_coconut.operator.itemgetter((1))).items()}), list)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldByKeyMap)  #346 (line in Coconut source)


foldByKeyHashMap = foldByKeyMap  #354 (line in Coconut source)


# Folds with effects:


def mapM_(func: _coconut.typing.Callable[[T.Any], T.Any]) -> FoldM[T.Any, Unit]:  #360 (line in Coconut source)
    """
    mapM_ :: Monad m => (a -> m ()) -> FoldM m a ()
    """  #363 (line in Coconut source)
    return FoldM(lambda _, x: func(x), pure(()), lambda _: pure(()))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #360 (line in Coconut source)


def sink(func: _coconut.typing.Callable[[T.Any], T.Any]) -> FoldM[T.Any, T.Any]:  #367 (line in Coconut source)
    """
    sink :: (Monoid w, Monad m) => (a -> m w) -> FoldM m a w
    """  #370 (line in Coconut source)
    return FoldM(lambda acc, x: (fmap)(lambda w: (mappend)(acc, w), func(x)), pure(mempty), pure)  #371 (line in Coconut source)


#: random :: FoldM IO a (Maybe a)
#: -- a random element, each being equally likely
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sink)  #367 (line in Coconut source)


if TYPE_CHECKING:  #376 (line in Coconut source)
    _coconut_lambda_7 = (lambda _coconut_lambda_arg_0, x: ([((fmap)(lambda i: (n + 1, Just(x) if i == 0 else m), randomRIO((0, n)))) for [n, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #377 (line in Coconut source)
else:  #376 (line in Coconut source)
    @_coconut_tco  #376 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #376 (line in Coconut source)
    def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #376 (line in Coconut source)
        _coconut_match_check_7 = False  #376 (line in Coconut source)
        if TYPE_CHECKING:  #376 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #376 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #376 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #376 (line in Coconut source)
            n = _coconut_sentinel  #376 (line in Coconut source)
            m = _coconut_sentinel  #376 (line in Coconut source)
            x = _coconut_sentinel  #376 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #376 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #376 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #376 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_args[0]  #376 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #376 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #376 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_11[0]  #376 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_11[1]  #376 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #376 (line in Coconut source)
                if not _coconut_match_kwargs:  #376 (line in Coconut source)
                    _coconut_match_check_7 = True  #376 (line in Coconut source)
        if _coconut_match_check_7:  #376 (line in Coconut source)
            n = _coconut_match_set_name_n  #376 (line in Coconut source)
            m = _coconut_match_set_name_m  #376 (line in Coconut source)
            x = _coconut_match_set_name_x  #376 (line in Coconut source)
        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #376 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((n, m), x) => randomRIO((0, n)) |> fmap$(i => (n + 1, Just(x) if i == 0 else m))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #376 (line in Coconut source)
        if _coconut_match_check_7 is False:  #376 (line in Coconut source)
            raise _coconut_FunctionMatchError('(def ((n, m), x) => randomRIO((0, n)) |> fmap$(i => (n + 1, Just(x) if i == 0 else m))),', _coconut_match_args, _coconut_match_kwargs)  #376 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda i: (n + 1, Just(x) if i == 0 else m), randomRIO((0, n)))  #377 (line in Coconut source)

if TYPE_CHECKING:  #376 (line in Coconut source)
    _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(IO.__pure__(m)) for [_coconut_wildcard, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #379 (line in Coconut source)
else:  #376 (line in Coconut source)
    @_coconut_tco  #376 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #376 (line in Coconut source)
    def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #376 (line in Coconut source)
        _coconut_match_check_8 = False  #376 (line in Coconut source)
        if TYPE_CHECKING:  #376 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #376 (line in Coconut source)
            m = _coconut_sentinel  #376 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #379 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #376 (line in Coconut source)
        if _coconut_match_args_len == 1:  #376 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_args[0]  #376 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #376 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_13[1]  #376 (line in Coconut source)
                if not _coconut_match_kwargs:  #376 (line in Coconut source)
                    _coconut_match_check_8 = True  #376 (line in Coconut source)
        if _coconut_match_check_8:  #376 (line in Coconut source)
            m = _coconut_match_set_name_m  #376 (line in Coconut source)
        if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #376 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((_, m)) => IO.__pure__(m)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #376 (line in Coconut source)
        if _coconut_match_check_8 is False:  #376 (line in Coconut source)
            raise _coconut_FunctionMatchError('(def ((_, m)) => IO.__pure__(m)),', _coconut_match_args, _coconut_match_kwargs)  #376 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(m)  #379 (line in Coconut source)

random: FoldM[T.Any, Maybe[T.Any]] = FoldM(  #376 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0, x: ([((fmap)(lambda i: (n + 1, Just(x) if i == 0 else m), randomRIO((0, n)))) for [n, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7)),  #377 (line in Coconut source)
    pure((0, nothing)),  #378 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(IO.__pure__(m)) for [_coconut_wildcard, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8)))  #379 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #376 (line in Coconut source)


def randomN(n: int) -> FoldM[T.Any, Maybe[T.List[T.Any]]]:  #383 (line in Coconut source)
    """
    randomN :: Vector v a => Int -> FoldM IO a (Maybe (v a))
    -- n random elements (reservoir sampling), if there are that many
    """  #387 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #388 (line in Coconut source)
    def _coconut_where_step_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #388 (line in Coconut source)
        _coconut_match_check_9 = False  #389 (line in Coconut source)
        if TYPE_CHECKING:  #389 (line in Coconut source)
            _coconut_match_set_name_seen = _coconut_sentinel  #389 (line in Coconut source)
            _coconut_match_set_name_kept = _coconut_sentinel  #389 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #389 (line in Coconut source)
            seen = _coconut_sentinel  #389 (line in Coconut source)
            kept = _coconut_sentinel  #389 (line in Coconut source)
            x = _coconut_sentinel  #389 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #389 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #389 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #389 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_args[0]  #389 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #389 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #389 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_14[0]  #389 (line in Coconut source)
                _coconut_match_set_name_kept = _coconut_match_temp_14[1]  #389 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_15  #389 (line in Coconut source)
                if not _coconut_match_kwargs:  #389 (line in Coconut source)
                    _coconut_match_check_9 = True  #389 (line in Coconut source)
        if _coconut_match_check_9:  #389 (line in Coconut source)
            seen = _coconut_match_set_name_seen  #389 (line in Coconut source)
            kept = _coconut_match_set_name_kept  #389 (line in Coconut source)
            x = _coconut_match_set_name_x  #389 (line in Coconut source)
        if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #389 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((seen, kept), x) = (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #389 (line in Coconut source)
        if _coconut_match_check_9 is False:  #389 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((seen, kept), x) = (', _coconut_match_args, _coconut_match_kwargs)  #389 (line in Coconut source)

        if seen < n:  #390 (line in Coconut source)
            return _coconut_tail_call_of(pure)((seen + 1, (*kept, x)))  #390 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda i: (seen + 1, (*kept[:i], x, *kept[i + 1:]) if i < n else kept), randomRIO((0, seen)))  #391 (line in Coconut source)


# Working with folds:


    if TYPE_CHECKING:  #389 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_0)  # type: ignore  #389 (line in Coconut source)
        def _coconut_where_step_0(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #389 (line in Coconut source)


    if TYPE_CHECKING:  #398 (line in Coconut source)
        _coconut_lambda_9 = (lambda _coconut_lambda_arg_0: ([(IO.__pure__(Just(_list(chosen)) if len(chosen) == n else nothing)) for [_coconut_wildcard, chosen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #398 (line in Coconut source)
    else:  #398 (line in Coconut source)
        @_coconut_tco  #398 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #398 (line in Coconut source)
        def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #398 (line in Coconut source)
            _coconut_match_check_10 = False  #398 (line in Coconut source)
            if TYPE_CHECKING:  #398 (line in Coconut source)
                _coconut_match_set_name_chosen = _coconut_sentinel  #398 (line in Coconut source)
                chosen = _coconut_sentinel  #398 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #398 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #398 (line in Coconut source)
            if _coconut_match_args_len == 1:  #398 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #398 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #398 (line in Coconut source)
                    _coconut_match_set_name_chosen = _coconut_match_temp_16[1]  #398 (line in Coconut source)
                    if not _coconut_match_kwargs:  #398 (line in Coconut source)
                        _coconut_match_check_10 = True  #398 (line in Coconut source)
            if _coconut_match_check_10:  #398 (line in Coconut source)
                chosen = _coconut_match_set_name_chosen  #398 (line in Coconut source)
            if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #398 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'FoldM(step, pure((0, ())), (def ((_, chosen)) => IO.__pure__(Just(_list(chosen)) if len(chosen) == n else nothing))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #398 (line in Coconut source)
            if _coconut_match_check_10 is False:  #398 (line in Coconut source)
                raise _coconut_FunctionMatchError('FoldM(step, pure((0, ())), (def ((_, chosen)) => IO.__pure__(Just(_list(chosen)) if len(chosen) == n else nothing))) where:', _coconut_match_args, _coconut_match_kwargs)  #398 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(Just(_list(chosen)) if len(chosen) == n else nothing)  #398 (line in Coconut source)

    return FoldM(_coconut_where_step_0, pure((0, ())), (((lambda _coconut_lambda_arg_0: ([(IO.__pure__(Just(_list(chosen)) if len(chosen) == n else nothing)) for [_coconut_wildcard, chosen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_9)))  #388 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomN)  #383 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def purely(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], f: Fold[T.Any, T.Any]) -> T.Any:  #398 (line in Coconut source)
    """
    purely :: (forall x. (x -> a -> x) -> x -> (x -> b) -> r) -> Fold a b -> r
    -- for functions that take the parts of a fold:
    --  purely((*parts) => Pipes.Prelude.fold(*parts, producer), L.sum)
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of(func)(f.step, f.begin, f.done)  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purely)  #398 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def purely_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: Fold[T.Any, T.Any]) -> T.Any:  #407 (line in Coconut source)
    """
    purely_ :: (forall x. (x -> a -> x) -> x -> x) -> Fold a b -> b
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(f.done)(func(f.step, f.begin))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purely_)  #407 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def impurely(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> T.Any:  #414 (line in Coconut source)
    """
    impurely :: (forall x. (x -> a -> m x) -> m x -> (x -> m b) -> r) -> FoldM m a b -> r
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(func)(f.step, f.begin, f.done)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impurely)  #414 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def impurely_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> T.Any:  #421 (line in Coconut source)
    """
    impurely_ :: Monad m => (forall x. (x -> a -> m x) -> m x -> m x) -> FoldM m a b -> m b
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of((bind))(func(f.step, f.begin), f.done)  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impurely_)  #421 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #428 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #428 (line in Coconut source)

def generalize(f: Fold[_coconut_typevar_A_9, _coconut_typevar_B_4]) -> FoldM[_coconut_typevar_A_9, _coconut_typevar_B_4]:  #428 (line in Coconut source)
    """
    generalize :: Monad m => Fold a b -> FoldM m a b
    """  #431 (line in Coconut source)
    return FoldM(_coconut_base_compose(f.step, (pure, 0, False)), pure(f.begin), _coconut_base_compose(f.done, (pure, 0, False)))  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generalize)  #428 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #435 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #435 (line in Coconut source)

def simplify(f: FoldM[_coconut_typevar_A_10, _coconut_typevar_B_5]) -> Fold[_coconut_typevar_A_10, _coconut_typevar_B_5]:  #435 (line in Coconut source)
    """
    simplify :: FoldM Identity a b -> Fold a b
    """  #438 (line in Coconut source)
    return Fold(_coconut_base_compose(f.step, (_identity, 0, False)), _identity(f.begin), _coconut_base_compose(f.done, (_identity, 0, False)))  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplify)  #435 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def _identity(m: T.Any) -> T.Any:  #442 (line in Coconut source)
    if (isinstance)(m, Identity):  #442 (line in Coconut source)
        return _coconut_tail_call_of(runIdentity)(m)  #442 (line in Coconut source)
    return m.val  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identity)  #442 (line in Coconut source)


def hoists(func: _coconut.typing.Callable[[T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #445 (line in Coconut source)
    """
    hoists :: (forall x. m x -> n x) -> FoldM m a b -> FoldM n a b
    """  #448 (line in Coconut source)
    return FoldM(_coconut_base_compose(f.step, (func, 0, False)), func(f.begin), _coconut_base_compose(f.done, (func, 0, False)))  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoists)  #445 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def lifts(f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #452 (line in Coconut source)
    """
    lifts :: (Monad m, MonadTrans t) => FoldM m a b -> FoldM (t m) a b
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(hoists)(lift, f)  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lifts)  #452 (line in Coconut source)


def duplicateM(f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #459 (line in Coconut source)
    """
    duplicateM :: Applicative m => FoldM m a b -> FoldM m a (FoldM m a b)
    -- a fold that gives a fold to go on with
    """  #463 (line in Coconut source)
    return FoldM(f.step, f.begin, lambda x: pure(FoldM(f.step, pure(x), f.done)))  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(duplicateM)  #459 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #467 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #467 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #467 (line in Coconut source)

def premap(func: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_6], f: Fold[_coconut_typevar_B_6, _coconut_typevar_R_0]) -> Fold[_coconut_typevar_A_11, _coconut_typevar_R_0]:  #467 (line in Coconut source)
    """
    premap :: (a -> b) -> Fold b r -> Fold a r
    -- fold(premap(func, f), xs) == fold(f, map(func, xs))
    """  #471 (line in Coconut source)
    return Fold(lambda acc, x: f.step(acc, func(x)), f.begin, f.done)  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(premap)  #467 (line in Coconut source)


def premapM(func: _coconut.typing.Callable[[T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #475 (line in Coconut source)
    """
    premapM :: Monad m => (a -> m b) -> FoldM m b r -> FoldM m a r
    """  #478 (line in Coconut source)
    return FoldM(lambda acc, x: (bind)(func(x), _coconut_partial(f.step, acc)), f.begin, f.done)  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(premapM)  #475 (line in Coconut source)


def postmapM(func: _coconut.typing.Callable[[T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #482 (line in Coconut source)
    """
    postmapM :: Monad m => (a -> m r) -> FoldM m x a -> FoldM m x r
    """  #485 (line in Coconut source)
    return FoldM(f.step, f.begin, lambda x: (bind)(f.done(x), func))  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postmapM)  #482 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #489 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #489 (line in Coconut source)

def prefilter(pred: _coconut.typing.Callable[[_coconut_typevar_A_12], bool], f: Fold[_coconut_typevar_A_12, _coconut_typevar_R_1]) -> Fold[_coconut_typevar_A_12, _coconut_typevar_R_1]:  #489 (line in Coconut source)
    """
    prefilter :: (a -> Bool) -> Fold a r -> Fold a r
    """  #492 (line in Coconut source)
    return Fold(lambda acc, x: f.step(acc, x) if pred(x) else acc, f.begin, f.done)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefilter)  #489 (line in Coconut source)


def prefilterM(pred: _coconut.typing.Callable[[T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #496 (line in Coconut source)
    """
    prefilterM :: Monad m => (a -> m Bool) -> FoldM m a r -> FoldM m a r
    """  #499 (line in Coconut source)
    return FoldM(lambda acc, x: (bind)(pred(x), (lambda ok: f.step(acc, x) if ok else pure(acc))), f.begin, f.done)  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefilterM)  #496 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #503 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #503 (line in Coconut source)

def predropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_13], bool], f: Fold[_coconut_typevar_A_13, _coconut_typevar_R_2]) -> Fold[_coconut_typevar_A_13, _coconut_typevar_R_2]:  #503 (line in Coconut source)
    """
    predropWhile :: (a -> Bool) -> Fold a r -> Fold a r
    -- ignores elements until one doesn't satisfy pred
    """  #507 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #508 (line in Coconut source)
    def _coconut_where_step_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #508 (line in Coconut source)
        _coconut_match_check_11 = False  #509 (line in Coconut source)
        if TYPE_CHECKING:  #509 (line in Coconut source)
            _coconut_match_set_name_dropping = _coconut_sentinel  #509 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #509 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #509 (line in Coconut source)
            dropping = _coconut_sentinel  #509 (line in Coconut source)
            acc = _coconut_sentinel  #509 (line in Coconut source)
            x = _coconut_sentinel  #509 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #509 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #509 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #509 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_args[0]  #509 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #509 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #509 (line in Coconut source)
                _coconut_match_set_name_dropping = _coconut_match_temp_17[0]  #509 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_17[1]  #509 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_18  #509 (line in Coconut source)
                if not _coconut_match_kwargs:  #509 (line in Coconut source)
                    _coconut_match_check_11 = True  #509 (line in Coconut source)
        if _coconut_match_check_11:  #509 (line in Coconut source)
            dropping = _coconut_match_set_name_dropping  #509 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #509 (line in Coconut source)
            x = _coconut_match_set_name_x  #509 (line in Coconut source)
        if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #509 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((dropping, acc), x) = (True, acc) if dropping and pred(x) else (False, f.step(acc, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #509 (line in Coconut source)
        if _coconut_match_check_11 is False:  #509 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((dropping, acc), x) = (True, acc) if dropping and pred(x) else (False, f.step(acc, x))', _coconut_match_args, _coconut_match_kwargs)  #509 (line in Coconut source)

        return (True, acc) if dropping and pred(x) else (False, f.step(acc, x))  #509 (line in Coconut source)


    if TYPE_CHECKING:  #509 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_1)  # type: ignore  #509 (line in Coconut source)
        def _coconut_where_step_1(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #509 (line in Coconut source)


    if TYPE_CHECKING:  #512 (line in Coconut source)
        _coconut_lambda_10 = (lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #512 (line in Coconut source)
    else:  #512 (line in Coconut source)
        @_coconut_tco  #512 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #512 (line in Coconut source)
        def _coconut_lambda_10(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #512 (line in Coconut source)
            _coconut_match_check_12 = False  #512 (line in Coconut source)
            if TYPE_CHECKING:  #512 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #512 (line in Coconut source)
                acc = _coconut_sentinel  #512 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #512 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #512 (line in Coconut source)
            if _coconut_match_args_len == 1:  #512 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #512 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 2):  #512 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_19[1]  #512 (line in Coconut source)
                    if not _coconut_match_kwargs:  #512 (line in Coconut source)
                        _coconut_match_check_12 = True  #512 (line in Coconut source)
            if _coconut_match_check_12:  #512 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #512 (line in Coconut source)
            if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #512 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Fold(step, (True, f.begin), (def ((_, acc)) => f.done(acc))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #512 (line in Coconut source)
            if _coconut_match_check_12 is False:  #512 (line in Coconut source)
                raise _coconut_FunctionMatchError('Fold(step, (True, f.begin), (def ((_, acc)) => f.done(acc))) where:', _coconut_match_args, _coconut_match_kwargs)  #512 (line in Coconut source)
            return _coconut_tail_call_of(f.done)(acc)  #512 (line in Coconut source)

    return Fold(_coconut_where_step_1, (True, f.begin), (((lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_10)))  #508 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(predropWhile)  #503 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #512 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #512 (line in Coconut source)

def drop(n: int, f: Fold[_coconut_typevar_A_14, _coconut_typevar_R_3]) -> Fold[_coconut_typevar_A_14, _coconut_typevar_R_3]:  #512 (line in Coconut source)
    """
    drop :: Natural -> Fold a b -> Fold a b
    -- ignores the first n elements
    """  #516 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #517 (line in Coconut source)
    def _coconut_where_step_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #517 (line in Coconut source)
        _coconut_match_check_13 = False  #518 (line in Coconut source)
        if TYPE_CHECKING:  #518 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #518 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #518 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #518 (line in Coconut source)
            left = _coconut_sentinel  #518 (line in Coconut source)
            acc = _coconut_sentinel  #518 (line in Coconut source)
            x = _coconut_sentinel  #518 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #518 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #518 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #518 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_args[0]  #518 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #518 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #518 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_20[0]  #518 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_20[1]  #518 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #518 (line in Coconut source)
                if not _coconut_match_kwargs:  #518 (line in Coconut source)
                    _coconut_match_check_13 = True  #518 (line in Coconut source)
        if _coconut_match_check_13:  #518 (line in Coconut source)
            left = _coconut_match_set_name_left  #518 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #518 (line in Coconut source)
            x = _coconut_match_set_name_x  #518 (line in Coconut source)
        if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #518 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((left, acc), x) = (left - 1, acc) if left > 0 else (0, f.step(acc, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #518 (line in Coconut source)
        if _coconut_match_check_13 is False:  #518 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((left, acc), x) = (left - 1, acc) if left > 0 else (0, f.step(acc, x))', _coconut_match_args, _coconut_match_kwargs)  #518 (line in Coconut source)

        return (left - 1, acc) if left > 0 else (0, f.step(acc, x))  #518 (line in Coconut source)


    if TYPE_CHECKING:  #518 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_2)  # type: ignore  #518 (line in Coconut source)
        def _coconut_where_step_2(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #518 (line in Coconut source)


    if TYPE_CHECKING:  #521 (line in Coconut source)
        _coconut_lambda_11 = (lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #521 (line in Coconut source)
    else:  #521 (line in Coconut source)
        @_coconut_tco  #521 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #521 (line in Coconut source)
        def _coconut_lambda_11(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #521 (line in Coconut source)
            _coconut_match_check_14 = False  #521 (line in Coconut source)
            if TYPE_CHECKING:  #521 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #521 (line in Coconut source)
                acc = _coconut_sentinel  #521 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #521 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #521 (line in Coconut source)
            if _coconut_match_args_len == 1:  #521 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #521 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 2):  #521 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_22[1]  #521 (line in Coconut source)
                    if not _coconut_match_kwargs:  #521 (line in Coconut source)
                        _coconut_match_check_14 = True  #521 (line in Coconut source)
            if _coconut_match_check_14:  #521 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #521 (line in Coconut source)
            if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #521 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Fold(step, (n, f.begin), (def ((_, acc)) => f.done(acc))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #521 (line in Coconut source)
            if _coconut_match_check_14 is False:  #521 (line in Coconut source)
                raise _coconut_FunctionMatchError('Fold(step, (n, f.begin), (def ((_, acc)) => f.done(acc))) where:', _coconut_match_args, _coconut_match_kwargs)  #521 (line in Coconut source)
            return _coconut_tail_call_of(f.done)(acc)  #521 (line in Coconut source)

    return Fold(_coconut_where_step_2, (n, f.begin), (((lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_11)))  #517 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #512 (line in Coconut source)


def dropM(n: int, f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #521 (line in Coconut source)
    """
    dropM :: Monad m => Natural -> FoldM m a b -> FoldM m a b
    """  #524 (line in Coconut source)
    @_coconut_tco  #525 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #525 (line in Coconut source)
    def _coconut_where_step_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #525 (line in Coconut source)
        _coconut_match_check_15 = False  #526 (line in Coconut source)
        if TYPE_CHECKING:  #526 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #526 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #526 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #526 (line in Coconut source)
            left = _coconut_sentinel  #526 (line in Coconut source)
            acc = _coconut_sentinel  #526 (line in Coconut source)
            x = _coconut_sentinel  #526 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #526 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #526 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #526 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_args[0]  #526 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #526 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 2):  #526 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_23[0]  #526 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_23[1]  #526 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #526 (line in Coconut source)
                if not _coconut_match_kwargs:  #526 (line in Coconut source)
                    _coconut_match_check_15 = True  #526 (line in Coconut source)
        if _coconut_match_check_15:  #526 (line in Coconut source)
            left = _coconut_match_set_name_left  #526 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #526 (line in Coconut source)
            x = _coconut_match_set_name_x  #526 (line in Coconut source)
        if _coconut_match_check_15 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #526 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((left, acc), x) =\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #526 (line in Coconut source)
        if _coconut_match_check_15 is False:  #526 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((left, acc), x) =', _coconut_match_args, _coconut_match_kwargs)  #526 (line in Coconut source)

        if left > 0:  #527 (line in Coconut source)
            return _coconut_tail_call_of(pure)((left - 1, acc))  #527 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda new: (0, new), f.step(acc, x))  #527 (line in Coconut source)


    if TYPE_CHECKING:  #526 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_3)  # type: ignore  #526 (line in Coconut source)
        def _coconut_where_step_3(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #526 (line in Coconut source)


    if TYPE_CHECKING:  #530 (line in Coconut source)
        _coconut_lambda_12 = (lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #530 (line in Coconut source)
    else:  #530 (line in Coconut source)
        @_coconut_tco  #530 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #530 (line in Coconut source)
        def _coconut_lambda_12(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #530 (line in Coconut source)
            _coconut_match_check_16 = False  #530 (line in Coconut source)
            if TYPE_CHECKING:  #530 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #530 (line in Coconut source)
                acc = _coconut_sentinel  #530 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #530 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #530 (line in Coconut source)
            if _coconut_match_args_len == 1:  #530 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #530 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 2):  #530 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_25[1]  #530 (line in Coconut source)
                    if not _coconut_match_kwargs:  #530 (line in Coconut source)
                        _coconut_match_check_16 = True  #530 (line in Coconut source)
            if _coconut_match_check_16:  #530 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #530 (line in Coconut source)
            if _coconut_match_check_16 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #530 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'FoldM(step, f.begin |> fmap$(acc => (n, acc)), (def ((_, acc)) => f.done(acc))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #530 (line in Coconut source)
            if _coconut_match_check_16 is False:  #530 (line in Coconut source)
                raise _coconut_FunctionMatchError('FoldM(step, f.begin |> fmap$(acc => (n, acc)), (def ((_, acc)) => f.done(acc))) where:', _coconut_match_args, _coconut_match_kwargs)  #530 (line in Coconut source)
            return _coconut_tail_call_of(f.done)(acc)  #530 (line in Coconut source)

    return FoldM(_coconut_where_step_3, (fmap)(lambda acc: (n, acc), f.begin), (((lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_12)))  #525 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropM)  #521 (line in Coconut source)


def either(f: Fold[T.Any, T.Any], g: Fold[T.Any, T.Any]) -> Fold[Either[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #530 (line in Coconut source)
    """
    either :: Fold a1 b1 -> Fold a2 b2 -> Fold (Either a1 a2) (b1, b2)
    -- f for what's in the Lefts, and g for what's in the Rights
    """  #534 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, e')  #535 (line in Coconut source)
    def _coconut_where_step_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #535 (line in Coconut source)
        _coconut_match_check_17 = False  #536 (line in Coconut source)
        if TYPE_CHECKING:  #536 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #536 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #536 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #536 (line in Coconut source)
            x = _coconut_sentinel  #536 (line in Coconut source)
            y = _coconut_sentinel  #536 (line in Coconut source)
            e = _coconut_sentinel  #536 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #536 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #536 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #536 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_args[0]  #536 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #536 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 2):  #536 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26[0]  #536 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_26[1]  #536 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_27  #536 (line in Coconut source)
                if not _coconut_match_kwargs:  #536 (line in Coconut source)
                    _coconut_match_check_17 = True  #536 (line in Coconut source)
        if _coconut_match_check_17:  #536 (line in Coconut source)
            x = _coconut_match_set_name_x  #536 (line in Coconut source)
            y = _coconut_match_set_name_y  #536 (line in Coconut source)
            e = _coconut_match_set_name_e  #536 (line in Coconut source)
        if _coconut_match_check_17 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #536 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((x, y), e) = (f.step(x, e.x), y) if e `isinstance` Left else (x, g.step(y, e.x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #536 (line in Coconut source)
        if _coconut_match_check_17 is False:  #536 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((x, y), e) = (f.step(x, e.x), y) if e `isinstance` Left else (x, g.step(y, e.x))', _coconut_match_args, _coconut_match_kwargs)  #536 (line in Coconut source)

        return (f.step(x, e.x), y) if (isinstance)(e, Left) else (x, g.step(y, e.x))  #536 (line in Coconut source)


    if TYPE_CHECKING:  #536 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_4)  # type: ignore  #536 (line in Coconut source)
        def _coconut_where_step_4(_coconut_match_arg_0: _coconut.typing.Any, /, e: _coconut.typing.Any): ...  #536 (line in Coconut source)


    if TYPE_CHECKING:  #539 (line in Coconut source)
        _coconut_lambda_13 = (lambda _coconut_lambda_arg_0: ([((f.done(x), g.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #539 (line in Coconut source)
    else:  #539 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #539 (line in Coconut source)
        def _coconut_lambda_13(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #539 (line in Coconut source)
            _coconut_match_check_18 = False  #539 (line in Coconut source)
            if TYPE_CHECKING:  #539 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #539 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #539 (line in Coconut source)
                x = _coconut_sentinel  #539 (line in Coconut source)
                y = _coconut_sentinel  #539 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #539 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #539 (line in Coconut source)
            if _coconut_match_args_len == 1:  #539 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #539 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 2):  #539 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28[0]  #539 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_28[1]  #539 (line in Coconut source)
                    if not _coconut_match_kwargs:  #539 (line in Coconut source)
                        _coconut_match_check_18 = True  #539 (line in Coconut source)
            if _coconut_match_check_18:  #539 (line in Coconut source)
                x = _coconut_match_set_name_x  #539 (line in Coconut source)
                y = _coconut_match_set_name_y  #539 (line in Coconut source)
            if _coconut_match_check_18 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #539 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Fold(step, (f.begin, g.begin), (def ((x, y)) => (f.done(x), g.done(y)))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #539 (line in Coconut source)
            if _coconut_match_check_18 is False:  #539 (line in Coconut source)
                raise _coconut_FunctionMatchError('Fold(step, (f.begin, g.begin), (def ((x, y)) => (f.done(x), g.done(y)))) where:', _coconut_match_args, _coconut_match_kwargs)  #539 (line in Coconut source)
            return (f.done(x), g.done(y))  #539 (line in Coconut source)

    return Fold(_coconut_where_step_4, (f.begin, g.begin), (((lambda _coconut_lambda_arg_0: ([((f.done(x), g.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_13)))  #535 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(either)  #530 (line in Coconut source)


def eitherM(f: FoldM[T.Any, T.Any], g: FoldM[T.Any, T.Any]) -> FoldM[Either[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #539 (line in Coconut source)
    """
    eitherM :: Monad m => FoldM m a1 b1 -> FoldM m a2 b2 -> FoldM m (Either a1 a2) (b1, b2)
    """  #542 (line in Coconut source)
    @_coconut_tco  #543 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, e')  #543 (line in Coconut source)
    def _coconut_where_step_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #543 (line in Coconut source)
        _coconut_match_check_19 = False  #544 (line in Coconut source)
        if TYPE_CHECKING:  #544 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #544 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #544 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #544 (line in Coconut source)
            x = _coconut_sentinel  #544 (line in Coconut source)
            y = _coconut_sentinel  #544 (line in Coconut source)
            e = _coconut_sentinel  #544 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #544 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #544 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #544 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_args[0]  #544 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #544 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 2):  #544 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_29[0]  #544 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_29[1]  #544 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_30  #544 (line in Coconut source)
                if not _coconut_match_kwargs:  #544 (line in Coconut source)
                    _coconut_match_check_19 = True  #544 (line in Coconut source)
        if _coconut_match_check_19:  #544 (line in Coconut source)
            x = _coconut_match_set_name_x  #544 (line in Coconut source)
            y = _coconut_match_set_name_y  #544 (line in Coconut source)
            e = _coconut_match_set_name_e  #544 (line in Coconut source)
        if _coconut_match_check_19 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #544 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((x, y), e) = (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #544 (line in Coconut source)
        if _coconut_match_check_19 is False:  #544 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((x, y), e) = (', _coconut_match_args, _coconut_match_kwargs)  #544 (line in Coconut source)

        if (isinstance)(e, Left):  #545 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(lambda new: (new, y), f.step(x, e.x))  #545 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda new: (x, new), g.step(y, e.x))  #546 (line in Coconut source)


    if TYPE_CHECKING:  #544 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_5)  # type: ignore  #544 (line in Coconut source)
        def _coconut_where_step_5(_coconut_match_arg_0: _coconut.typing.Any, /, e: _coconut.typing.Any): ...  #544 (line in Coconut source)


    if TYPE_CHECKING:  #550 (line in Coconut source)
        _coconut_lambda_14 = (lambda _coconut_lambda_arg_0: ([(liftA2((_coconut_comma_op), f.done(x), g.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #550 (line in Coconut source)
    else:  #550 (line in Coconut source)
        @_coconut_tco  #550 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #550 (line in Coconut source)
        def _coconut_lambda_14(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #550 (line in Coconut source)
            _coconut_match_check_20 = False  #550 (line in Coconut source)
            if TYPE_CHECKING:  #550 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #550 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #550 (line in Coconut source)
                x = _coconut_sentinel  #550 (line in Coconut source)
                y = _coconut_sentinel  #550 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #550 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #550 (line in Coconut source)
            if _coconut_match_args_len == 1:  #550 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #550 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 2):  #550 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31[0]  #550 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_31[1]  #550 (line in Coconut source)
                    if not _coconut_match_kwargs:  #550 (line in Coconut source)
                        _coconut_match_check_20 = True  #550 (line in Coconut source)
            if _coconut_match_check_20:  #550 (line in Coconut source)
                x = _coconut_match_set_name_x  #550 (line in Coconut source)
                y = _coconut_match_set_name_y  #550 (line in Coconut source)
            if _coconut_match_check_20 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #550 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'FoldM(step, liftA2((,), f.begin, g.begin), (def ((x, y)) => liftA2((,), f.done(x), g.done(y)))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #550 (line in Coconut source)
            if _coconut_match_check_20 is False:  #550 (line in Coconut source)
                raise _coconut_FunctionMatchError('FoldM(step, liftA2((,), f.begin, g.begin), (def ((x, y)) => liftA2((,), f.done(x), g.done(y)))) where:', _coconut_match_args, _coconut_match_kwargs)  #550 (line in Coconut source)
            return _coconut_tail_call_of(liftA2)((_coconut_comma_op), f.done(x), g.done(y))  #550 (line in Coconut source)

    return FoldM(_coconut_where_step_5, liftA2((_coconut_comma_op), f.begin, g.begin), (((lambda _coconut_lambda_arg_0: ([(liftA2((_coconut_comma_op), f.done(x), g.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_14)))  #543 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherM)  #539 (line in Coconut source)


def nest(f: Fold[T.Any, T.Any]) -> Fold[T.Any, T.Any]:  #550 (line in Coconut source)
    """
    nest :: Applicative f => Fold a b -> Fold (f a) (f b)
    """  #553 (line in Coconut source)
    return Fold(lambda acc, m: liftA2(f.step, acc, m), pure(f.begin), _coconut_partial(fmap, f.done))  #554 (line in Coconut source)


# Folding over optics:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nest)  #550 (line in Coconut source)


def handles(l: _Optic, f: Fold[T.Any, T.Any]) -> Fold[T.Any, T.Any]:  #560 (line in Coconut source)
    """
    handles :: Handler a b -> Fold b r -> Fold a r
    -- f on the foci of an optic in each element:
    --  fold(handles(_Just, sum), [Just(1), nothing, Just(2)]) == 3
    """  #565 (line in Coconut source)
    return Fold(lambda acc, s: reduce(f.step, toListOf(l, s), acc), f.begin, f.done)  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handles)  #560 (line in Coconut source)


@_coconut_tco  #569 (line in Coconut source)
def foldOver(l: _Optic, f: Fold[T.Any, T.Any], s: T.Any) -> T.Any:  #569 (line in Coconut source)
    """
    foldOver :: Handler s a -> Fold a b -> s -> b
    """  #572 (line in Coconut source)
    return _coconut_tail_call_of(fold)(f, toListOf(l, s))  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldOver)  #569 (line in Coconut source)


class EndoM(_coconut.typing.NamedTuple("EndoM", [("appEndoM", '_coconut.typing.Callable[[T.Any], T.Any]')]), Newtype):  #576 (line in Coconut source)
    """
    newtype EndoM m a = EndoM { appEndoM :: a -> m a }
    """  #579 (line in Coconut source)

    __slots__ = ()  #576 (line in Coconut source)
    _coconut_is_data = True  #576 (line in Coconut source)
    __match_args__ = ('appEndoM',)  #576 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #576 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #576 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #576 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #576 (line in Coconut source)
    def __eq__(self, other):  #576 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #576 (line in Coconut source)
    def __hash__(self):  #576 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #576 (line in Coconut source)
    if not TYPE_CHECKING:  #576 (line in Coconut source)
        appEndoM: _coconut.typing.Callable[[T.Any], T.Any]  #576 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #576 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #576 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #576 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #576 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #576 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (appEndoM,) = _coconut.data_field_getters(1)  #576 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #576 (line in Coconut source)

    def __mappend__(self, other: EndoM) -> EndoM:  #581 (line in Coconut source)
        return EndoM(lambda x: (bind)(other.appEndoM(x), self.appEndoM))  #581 (line in Coconut source)


    @staticmethod  #583 (line in Coconut source)
    def __mempty__() -> EndoM:  #584 (line in Coconut source)
        return EndoM(pure)  #584 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('appEndoM',))  #584 (line in Coconut source)

def handlesM(l: _Optic, f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #587 (line in Coconut source)
    """
    handlesM :: Monad m => HandlerM m a b -> FoldM m b r -> FoldM m a r
    """  #590 (line in Coconut source)
    return FoldM(lambda acc, s: foldlM(f.step, acc, toListOf(l, s)), f.begin, f.done)  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handlesM)  #587 (line in Coconut source)


@_coconut_tco  #594 (line in Coconut source)
def foldOverM(l: _Optic, f: FoldM[T.Any, T.Any], s: T.Any) -> T.Any:  #594 (line in Coconut source)
    """
    foldOverM :: Monad m => HandlerM m s a -> FoldM m a b -> s -> m b
    """  #597 (line in Coconut source)
    return _coconut_tail_call_of(foldM)(f, toListOf(l, s))  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldOverM)  #594 (line in Coconut source)


__all__ = [  #601 (line in Coconut source)
    "folded",  #602 (line in Coconut source)
    "filtered",  #603 (line in Coconut source)
    "Fold",  #604 (line in Coconut source)
    "FoldM",  #605 (line in Coconut source)
    "fold",  #606 (line in Coconut source)
    "foldM",  #607 (line in Coconut source)
    "scan",  #608 (line in Coconut source)
    "prescan",  #609 (line in Coconut source)
    "postscan",  #610 (line in Coconut source)
    "_Fold1",  #611 (line in Coconut source)
    "mconcat",  #612 (line in Coconut source)
    "foldMap",  #613 (line in Coconut source)
    "head",  #614 (line in Coconut source)
    "last",  #615 (line in Coconut source)
    "lastDef",  #616 (line in Coconut source)
    "lastN",  #617 (line in Coconut source)
    "null",  #618 (line in Coconut source)
    "length",  #619 (line in Coconut source)
    "genericLength",  #620 (line in Coconut source)
    "and_",  #621 (line in Coconut source)
    "or_",  #622 (line in Coconut source)
    "all",  #623 (line in Coconut source)
    "any",  #624 (line in Coconut source)
    "sum",  #625 (line in Coconut source)
    "product",  #626 (line in Coconut source)
    "mean",  #627 (line in Coconut source)
    "variance",  #628 (line in Coconut source)
    "std",  #629 (line in Coconut source)
    "maximum",  #630 (line in Coconut source)
    "minimum",  #631 (line in Coconut source)
    "maximumBy",  #632 (line in Coconut source)
    "minimumBy",  #633 (line in Coconut source)
    "elem",  #634 (line in Coconut source)
    "notElem",  #635 (line in Coconut source)
    "find",  #636 (line in Coconut source)
    "lookup",  #637 (line in Coconut source)
    "findIndex",  #638 (line in Coconut source)
    "elemIndex",  #639 (line in Coconut source)
    "index",  #640 (line in Coconut source)
    "genericIndex",  #641 (line in Coconut source)
    "list",  #642 (line in Coconut source)
    "revList",  #643 (line in Coconut source)
    "nub",  #644 (line in Coconut source)
    "eqNub",  #645 (line in Coconut source)
    "set",  #646 (line in Coconut source)
    "hashSet",  #647 (line in Coconut source)
    "map",  #648 (line in Coconut source)
    "hashMap",  #649 (line in Coconut source)
    "vector",  #650 (line in Coconut source)
    "groupBy",  #651 (line in Coconut source)
    "foldByKeyMap",  #652 (line in Coconut source)
    "foldByKeyHashMap",  #653 (line in Coconut source)
    "mapM_",  #654 (line in Coconut source)
    "sink",  #655 (line in Coconut source)
    "random",  #656 (line in Coconut source)
    "randomN",  #657 (line in Coconut source)
    "purely",  #658 (line in Coconut source)
    "purely_",  #659 (line in Coconut source)
    "impurely",  #660 (line in Coconut source)
    "impurely_",  #661 (line in Coconut source)
    "generalize",  #662 (line in Coconut source)
    "simplify",  #663 (line in Coconut source)
    "hoists",  #664 (line in Coconut source)
    "lifts",  #665 (line in Coconut source)
    "duplicateM",  #666 (line in Coconut source)
    "premap",  #667 (line in Coconut source)
    "premapM",  #668 (line in Coconut source)
    "postmapM",  #669 (line in Coconut source)
    "prefilter",  #670 (line in Coconut source)
    "prefilterM",  #671 (line in Coconut source)
    "predropWhile",  #672 (line in Coconut source)
    "drop",  #673 (line in Coconut source)
    "dropM",  #674 (line in Coconut source)
    "either",  #675 (line in Coconut source)
    "eitherM",  #676 (line in Coconut source)
    "nest",  #677 (line in Coconut source)
    "handles",  #678 (line in Coconut source)
    "foldOver",  #679 (line in Coconut source)
    "EndoM",  #680 (line in Coconut source)
    "handlesM",  #681 (line in Coconut source)
    "foldOverM"]  #682 (line in Coconut source)
