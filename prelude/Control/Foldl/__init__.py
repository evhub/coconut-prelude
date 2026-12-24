#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8ce878c8

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_Fold(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]', 'T.Any', '_coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #39 (line in Coconut source)
        __match_args__ = ('step', 'begin', 'done')  #39 (line in Coconut source)
        def __new__(cls,  #39 (line in Coconut source)
            step: '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_0], T.Any]',  #40 (line in Coconut source)
            begin: 'T.Any',  #41 (line in Coconut source)
            done: '_coconut.typing.Callable[[T.Any], _coconut_typevar_B_0]'):  #42 (line in Coconut source)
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
class Fold(_coconut_data_fields_Fold[_coconut_typevar_A_0, _coconut_typevar_B_0],  #39 (line in Coconut source)
    LiftedNum, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #43 (line in Coconut source)
    """
    data Fold a b = forall x. Fold (x -> a -> x) x (x -> b)
    -- a left fold: the step, the initial accumulator, and a function that
    --  gets the result from the last one
    """  #48 (line in Coconut source)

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

    def __fmap__(  #50 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> Fold[_coconut_typevar_A_0, _coconut_typevar_C_0]:  #51 (line in Coconut source)
        return Fold(  #50 (line in Coconut source)
            self.step, self.begin, _coconut_base_compose(self.done, (func, 0, False)))  #51 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    def __pure__(x: T.Any) -> Fold[T.Any, T.Any]:  #55 (line in Coconut source)
        return Fold(lambda _, _x: (), (), const(x))  #55 (line in Coconut source)


    def __ap__(self, other: Fold[_coconut_typevar_A_0, T.Any]) -> Fold[_coconut_typevar_A_0, T.Any]:  #57 (line in Coconut source)
        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0, a: ([((self.step(x, a), other.step(y, a))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #58 (line in Coconut source)
        else:  #57 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0, a')  #57 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                _coconut_match_check_0 = False  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #57 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #57 (line in Coconut source)
                    x = _coconut_sentinel  #57 (line in Coconut source)
                    y = _coconut_sentinel  #57 (line in Coconut source)
                    a = _coconut_sentinel  #57 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #57 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #57 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #57 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #57 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #57 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_0[1]  #57 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_1  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    x = _coconut_match_set_name_x  #57 (line in Coconut source)
                    y = _coconut_match_set_name_y  #57 (line in Coconut source)
                    a = _coconut_match_set_name_a  #57 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #57 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((x, y), a) => (self.step(x, a), other.step(y, a))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                if _coconut_match_check_0 is False:  #57 (line in Coconut source)
                    raise _coconut_FunctionMatchError('(def ((x, y), a) => (self.step(x, a), other.step(y, a))),', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                return (self.step(x, a), other.step(y, a))  #58 (line in Coconut source)

        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(T.cast(T.Any, self).done(x)(other.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #60 (line in Coconut source)
        else:  #57 (line in Coconut source)
            @_coconut_tco  #57 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #57 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                _coconut_match_check_1 = False  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #57 (line in Coconut source)
                    x = _coconut_sentinel  #57 (line in Coconut source)
                    y = _coconut_sentinel  #57 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #57 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #57 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #57 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #57 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #57 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_2[1]  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_1 = True  #57 (line in Coconut source)
                if _coconut_match_check_1:  #57 (line in Coconut source)
                    x = _coconut_match_set_name_x  #57 (line in Coconut source)
                    y = _coconut_match_set_name_y  #57 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #57 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((x, y)) => T.cast(T.Any, self).done(x)(other.done(y))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                if _coconut_match_check_1 is False:  #57 (line in Coconut source)
                    raise _coconut_FunctionMatchError('(def ((x, y)) => T.cast(T.Any, self).done(x)(other.done(y))),', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                return _coconut_tail_call_of(T.cast(T.Any, self).done(x))(other.done(y))  #60 (line in Coconut source)

        return Fold(  #57 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0, a: ([((self.step(x, a), other.step(y, a))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #58 (line in Coconut source)
            (self.begin, other.begin),  #59 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(T.cast(T.Any, self).done(x)(other.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #60 (line in Coconut source)


    @_coconut_tco  #63 (line in Coconut source)
    def __mappend__(self, other: Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]) -> Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]:  #63 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __mempty__() -> Fold[T.Any, T.Any]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(Fold.__pure__)(mempty)  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __dimap__(  #68 (line in Coconut source)
        self,  #69 (line in Coconut source)
        f: _coconut.typing.Callable[[T.Any], T.Any],  #70 (line in Coconut source)
        g: _coconut.typing.Callable[[T.Any], T.Any]  #71 (line in Coconut source)
        ) -> Fold[T.Any, T.Any]:  #72 (line in Coconut source)
        return _coconut_tail_call_of(premap)(f, fmap(g, self))  #72 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __extract__(self) -> _coconut_typevar_B_0:  #74 (line in Coconut source)
        return _coconut_tail_call_of(self.done)(self.begin)  #74 (line in Coconut source)


    def __duplicate__(self) -> Fold[_coconut_typevar_A_0, Fold[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #76 (line in Coconut source)
        return Fold(  #76 (line in Coconut source)
            self.step, self.begin, lambda x: Fold(self.step, x, self.done))  #77 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'begin', 'done'))  #76 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #81 (line in Coconut source)
if TYPE_CHECKING:  #81 (line in Coconut source)
    class _coconut_data_fields_FoldM(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]', 'T.Any', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #81 (line in Coconut source)
        __match_args__ = ('step', 'begin', 'done')  #81 (line in Coconut source)
        def __new__(cls,  #81 (line in Coconut source)
            step: '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]',  #82 (line in Coconut source)
            begin: 'T.Any',  #83 (line in Coconut source)
            done: '_coconut.typing.Callable[[T.Any], T.Any]') -> 'FoldM[_coconut_typevar_A_1, _coconut.typing.Any]':  #84 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def step(self) -> '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def begin(self) -> 'T.Any':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def done(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    class _coconut_data_fields_FoldM(_coconut.typing.NamedTuple("FoldM", [("step", '_coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]'), ("begin", 'T.Any'), ("done", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #81 (line in Coconut source)
        __slots__ = ()  #81 (line in Coconut source)
class FoldM(_coconut_data_fields_FoldM[_coconut_typevar_A_1, _coconut_typevar_B_1],  #81 (line in Coconut source)
    LiftedNum, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #85 (line in Coconut source)
    """
    data FoldM m a b = forall x. FoldM (x -> a -> m x) (m x) (x -> m b)
    """  #88 (line in Coconut source)

    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('step', 'begin', 'done')  #81 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], T.Any]  #81 (line in Coconut source)
        begin: T.Any  #81 (line in Coconut source)
        done: _coconut.typing.Callable[[T.Any], T.Any]  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, begin, done,) = _coconut.data_field_getters(3)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_1], T.Any]) -> FoldM[_coconut_typevar_A_1, T.Any]:  #90 (line in Coconut source)
        return FoldM(self.step, self.begin, lambda x: (fmap)(func, self.done(x)))  #91 (line in Coconut source)


    @staticmethod  #93 (line in Coconut source)
    def __pure__(x: T.Any) -> FoldM[T.Any, T.Any]:  #94 (line in Coconut source)
        return FoldM(  #94 (line in Coconut source)
            lambda _, _x: pure(()), pure(()), lambda _: pure(x))  #95 (line in Coconut source)


    def __ap__(self, other: FoldM[_coconut_typevar_A_1, T.Any]) -> FoldM[_coconut_typevar_A_1, T.Any]:  #98 (line in Coconut source)
        if TYPE_CHECKING:  #98 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0, a: ([(liftA2((_coconut_comma_op), self.step(x, a), other.step(y, a))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #99 (line in Coconut source)
        else:  #98 (line in Coconut source)
            @_coconut_tco  #98 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0, a')  #98 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
                _coconut_match_check_2 = False  #98 (line in Coconut source)
                if TYPE_CHECKING:  #98 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #98 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #98 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #98 (line in Coconut source)
                    x = _coconut_sentinel  #98 (line in Coconut source)
                    y = _coconut_sentinel  #98 (line in Coconut source)
                    a = _coconut_sentinel  #98 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #98 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #98 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #98 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #98 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #98 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #98 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[1]  #98 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_4  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_2 = True  #98 (line in Coconut source)
                if _coconut_match_check_2:  #98 (line in Coconut source)
                    x = _coconut_match_set_name_x  #98 (line in Coconut source)
                    y = _coconut_match_set_name_y  #98 (line in Coconut source)
                    a = _coconut_match_set_name_a  #98 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #98 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((x, y), a) => liftA2((,), self.step(x, a), other.step(y, a))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
                if _coconut_match_check_2 is False:  #98 (line in Coconut source)
                    raise _coconut_FunctionMatchError('(def ((x, y), a) => liftA2((,), self.step(x, a), other.step(y, a))),', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
                return _coconut_tail_call_of(liftA2)((_coconut_comma_op), self.step(x, a), other.step(y, a))  #99 (line in Coconut source)

        @_coconut_tco  #98 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #98 (line in Coconut source)
        def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
            _coconut_match_check_3 = False  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #98 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #98 (line in Coconut source)
                x = _coconut_sentinel  #98 (line in Coconut source)
                y = _coconut_sentinel  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #98 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #98 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
            if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #98 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #98 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5[0]  #98 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_5[1]  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_3 = True  #98 (line in Coconut source)
            if _coconut_match_check_3:  #98 (line in Coconut source)
                x = _coconut_match_set_name_x  #98 (line in Coconut source)
                y = _coconut_match_set_name_y  #98 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #98 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((x, y)) => liftA2((def (f: T.Any, z) => f(z)), self.done(x), other.done(y))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
            if _coconut_match_check_3 is False:  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((x, y)) => liftA2((def (f: T.Any, z) => f(z)), self.done(x), other.done(y))),', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            @_coconut_tco  #98 (line in Coconut source)
            def _coconut_lambda_4(f: T.Any, z):  #101 (line in Coconut source)
                return _coconut_tail_call_of(f)(z)  #101 (line in Coconut source)
            if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None,  #98 (line in Coconut source)
                lambda: {"T": lambda: T})  #101 (line in Coconut source)



            return _coconut_tail_call_of(liftA2)((_coconut_lambda_4), self.done(x), other.done(y))  #103 (line in Coconut source)

        return FoldM(  #98 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0, a: ([(liftA2((_coconut_comma_op), self.step(x, a), other.step(y, a))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #99 (line in Coconut source)
            liftA2((_coconut_comma_op), self.begin, other.begin),  #100 (line in Coconut source)
            (_coconut_lambda_3))  #101 (line in Coconut source)


    @_coconut_tco  #104 (line in Coconut source)
    def __mappend__(self, other: FoldM[_coconut_typevar_A_1, _coconut_typevar_B_1]) -> FoldM[_coconut_typevar_A_1, _coconut_typevar_B_1]:  #104 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #104 (line in Coconut source)
            mappend, self, other)  #105 (line in Coconut source)


    @staticmethod  #108 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def __mempty__() -> FoldM[T.Any, T.Any]:  #109 (line in Coconut source)
        return _coconut_tail_call_of(FoldM.__pure__)(mempty)  #109 (line in Coconut source)


    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> FoldM[T.Any, T.Any]:  #111 (line in Coconut source)
        return FoldM(lambda x, a: self.step(x, f(a)), self.begin, lambda x: (fmap)(g, self.done(x)))  #112 (line in Coconut source)


# Running folds:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'begin', 'done'))  #112 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #118 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def fold(f: Fold[_coconut_typevar_A_2, _coconut_typevar_B_2], xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut_typevar_B_2:  #118 (line in Coconut source)
    """
    fold :: Foldable f => Fold a b -> f a -> b
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(f.done)(reduce(f.step, toList(xs), f.begin))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def foldM(f: FoldM[T.Any, T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #125 (line in Coconut source)
    """
    foldM :: (Foldable f, Monad m) => FoldM m a b -> f a -> m b
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of((bind))(f.begin, (lambda x: (bind)(foldlM(f.step, x, xs), f.done)))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #125 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #132 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def scan(f: Fold[_coconut_typevar_A_3, _coconut_typevar_B_3], xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut.typing.Iterable[_coconut_typevar_B_3]:  #132 (line in Coconut source)
    """
    scan :: Fold a b -> [a] -> [b]
    -- the result after each element, starting with none of them (lazily)
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of((_map))(f.done, _scan(f.step, xs, f.begin))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #132 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def prescan(f: Fold[T.Any, T.Any], xs: T.Any) -> T.Any:  #140 (line in Coconut source)
    """
    prescan :: Traversable t => Fold a b -> t a -> t b
    -- the result before each element
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(_along)(f, xs, 0)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prescan)  #140 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def postscan(f: Fold[T.Any, T.Any], xs: T.Any) -> T.Any:  #148 (line in Coconut source)
    """
    postscan :: Traversable t => Fold a b -> t a -> t b
    -- the result after each element
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_along)(f, xs, 1)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postscan)  #148 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def _along(f: Fold[T.Any, T.Any], xs: T.Any, start: int) -> T.Any:  #156 (line in Coconut source)
    from prelude.Control.Lens.Internal import refill  #157 (line in Coconut source)
    from prelude.Control.Lens.Traversal import traversed  #158 (line in Coconut source)
    return _coconut_tail_call_of(refill)(traversed, xs, _coconut_iter_getitem(scan(f, toList(xs)), _coconut.slice(start, None)))  #159 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #156 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #165 (line in Coconut source)

def _Fold1(step: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_A_4], _coconut_typevar_A_4]) -> Fold[_coconut_typevar_A_4, Maybe[_coconut_typevar_A_4]]:  #165 (line in Coconut source)
    """
    _Fold1 :: (a -> a -> a) -> Fold a (Maybe a)
    -- a fold with no initial accumulator, which gives Nothing for no elements
    """  #169 (line in Coconut source)
    return Fold(  #170 (line in Coconut source)
        lambda m, x: Just(step(m.x, x)) if (isinstance)(m, Just) else Just(x), nothing, ident)  #171 (line in Coconut source)


#: mconcat :: Monoid a => Fold a a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_Fold1)  #165 (line in Coconut source)


mconcat: Fold[T.Any, T.Any] = Fold(mappend, mempty, ident)  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)


def foldMap(func: _coconut.typing.Callable[[T.Any], T.Any], done: _coconut.typing.Callable[[T.Any], T.Any]) -> Fold[T.Any, T.Any]:  #179 (line in Coconut source)
    """
    foldMap :: Monoid w => (a -> w) -> (w -> b) -> Fold a b
    """  #182 (line in Coconut source)
    return Fold(lambda acc, x: (mappend)(acc, func(x)), mempty, done)  #183 (line in Coconut source)


#: head :: Fold a (Maybe a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #179 (line in Coconut source)


head: Fold[T.Any, Maybe[T.Any]] = _Fold1(lambda x, _: x)  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)

#: last :: Fold a (Maybe a)
last: Fold[T.Any, Maybe[T.Any]] = _Fold1(lambda _, x: x)  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #193 (line in Coconut source)

def lastDef(default: _coconut_typevar_A_5) -> Fold[_coconut_typevar_A_5, _coconut_typevar_A_5]:  #193 (line in Coconut source)
    """
    lastDef :: a -> Fold a a
    """  #196 (line in Coconut source)
    return Fold(lambda _, x: x, default, ident)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastDef)  #193 (line in Coconut source)


def lastN(n: int) -> Fold[T.Any, T.List[T.Any]]:  #200 (line in Coconut source)
    """
    lastN :: Int -> Fold a [a]
    """  #203 (line in Coconut source)
    return Fold(lambda acc, x: (*acc, x)[-n:] if n > 0 else (), (), _list)  #204 (line in Coconut source)


#: null :: Fold a Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastN)  #200 (line in Coconut source)


null: Fold[T.Any, bool] = Fold(lambda _, _x: False, True, ident)  #208 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #208 (line in Coconut source)

#: length :: Fold a Int
length: Fold[T.Any, int] = Fold(lambda n, _: n + 1, 0, ident)  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #211 (line in Coconut source)

genericLength = length  #213 (line in Coconut source)

#: and :: Fold Bool Bool
and_: Fold[bool, bool] = Fold(lambda x, y: x and y, True, ident)  #216 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #216 (line in Coconut source)

#: or :: Fold Bool Bool
or_: Fold[bool, bool] = Fold(lambda x, y: x or y, False, ident)  #219 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #219 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #222 (line in Coconut source)

def all(pred: _coconut.typing.Callable[[_coconut_typevar_A_6], bool]) -> Fold[_coconut_typevar_A_6, bool]:  #222 (line in Coconut source)
    """
    all :: (a -> Bool) -> Fold a Bool
    """  #225 (line in Coconut source)
    return Fold(lambda ok, x: ok and pred(x), True, ident)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #222 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #229 (line in Coconut source)

def any(pred: _coconut.typing.Callable[[_coconut_typevar_A_7], bool]) -> Fold[_coconut_typevar_A_7, bool]:  #229 (line in Coconut source)
    """
    any :: (a -> Bool) -> Fold a Bool
    """  #232 (line in Coconut source)
    return Fold(lambda ok, x: ok or pred(x), False, ident)  #233 (line in Coconut source)


#: sum :: Num a => Fold a a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #229 (line in Coconut source)


sum: Fold[T.Any, T.Any] = Fold((_coconut.operator.add), 0, ident)  #237 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #237 (line in Coconut source)

#: product :: Num a => Fold a a
product: Fold[T.Any, T.Any] = Fold((_coconut.operator.mul), 1, ident)  #240 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #240 (line in Coconut source)


@_coconut_match_params('1 _coconut_match_arg_0, x')  #243 (line in Coconut source)
def _next_mean(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #243 (line in Coconut source)
    _coconut_match_check_4 = False  #243 (line in Coconut source)
    if TYPE_CHECKING:  #243 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_sentinel  #243 (line in Coconut source)
        _coconut_match_set_name_m = _coconut_sentinel  #243 (line in Coconut source)
        _coconut_match_set_name_s = _coconut_sentinel  #243 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #243 (line in Coconut source)
        n = _coconut_sentinel  #243 (line in Coconut source)
        m = _coconut_sentinel  #243 (line in Coconut source)
        s = _coconut_sentinel  #243 (line in Coconut source)
        x = _coconut_sentinel  #243 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #243 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #243 (line in Coconut source)
    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #243 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_args[0]  #243 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #243 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 3):  #243 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_6[0]  #243 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_match_temp_6[1]  #243 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_6[2]  #243 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_7  #243 (line in Coconut source)
            if not _coconut_match_kwargs:  #243 (line in Coconut source)
                _coconut_match_check_4 = True  #243 (line in Coconut source)
    if _coconut_match_check_4:  #243 (line in Coconut source)
        n = _coconut_match_set_name_n  #243 (line in Coconut source)
        m = _coconut_match_set_name_m  #243 (line in Coconut source)
        s = _coconut_match_set_name_s  #243 (line in Coconut source)
        x = _coconut_match_set_name_x  #243 (line in Coconut source)
    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #243 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _next_mean((n, m, s), x) = (n + 1, m + d / (n + 1), s + d * d * n / (n + 1)) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #243 (line in Coconut source)
    if _coconut_match_check_4 is False:  #243 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _next_mean((n, m, s), x) = (n + 1, m + d / (n + 1), s + d * d * n / (n + 1)) where:', _coconut_match_args, _coconut_match_kwargs)  #243 (line in Coconut source)

    _coconut_where_d_0 = x - m  #244 (line in Coconut source)


#: mean :: Fractional a => Fold a a
#: -- the numerically stable mean (0 if there are no elements)
    return (n + 1, m + _coconut_where_d_0 / (n + 1), s + _coconut_where_d_0 * _coconut_where_d_0 * n / (n + 1))  #243 (line in Coconut source)

if TYPE_CHECKING:  #243 (line in Coconut source)
    @_coconut_match_signature(_next_mean)  # type: ignore  #243 (line in Coconut source)
    def _next_mean(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #243 (line in Coconut source)


mean: Fold[T.Any, T.Any] = Fold(_next_mean, (0, 0, 0), _coconut.operator.itemgetter((1)))  #249 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #249 (line in Coconut source)

#: variance :: Fractional a => Fold a a
#: -- the population variance
if TYPE_CHECKING:  #253 (line in Coconut source)
    _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(s / n if n else 0) for [n, _coconut_wildcard, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #253 (line in Coconut source)
else:  #253 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #253 (line in Coconut source)
    def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #253 (line in Coconut source)
        _coconut_match_check_5 = False  #253 (line in Coconut source)
        if TYPE_CHECKING:  #253 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #253 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #253 (line in Coconut source)
            n = _coconut_sentinel  #253 (line in Coconut source)
            s = _coconut_sentinel  #253 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #253 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #253 (line in Coconut source)
        if _coconut_match_args_len == 1:  #253 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[0]  #253 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 3):  #253 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_8[0]  #253 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8[2]  #253 (line in Coconut source)
                if not _coconut_match_kwargs:  #253 (line in Coconut source)
                    _coconut_match_check_5 = True  #253 (line in Coconut source)
        if _coconut_match_check_5:  #253 (line in Coconut source)
            n = _coconut_match_set_name_n  #253 (line in Coconut source)
            s = _coconut_match_set_name_s  #253 (line in Coconut source)
        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #253 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'variance: Fold[T.Any, T.Any] = Fold(_next_mean, (0, 0, 0), (def ((n, _, s)) => s / n if n else 0))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #253 (line in Coconut source)
        if _coconut_match_check_5 is False:  #253 (line in Coconut source)
            raise _coconut_FunctionMatchError('variance: Fold[T.Any, T.Any] = Fold(_next_mean, (0, 0, 0), (def ((n, _, s)) => s / n if n else 0))', _coconut_match_args, _coconut_match_kwargs)  #253 (line in Coconut source)
        return s / n if n else 0  #253 (line in Coconut source)

variance: Fold[T.Any, T.Any] = Fold(_next_mean, (0, 0, 0), (((lambda _coconut_lambda_arg_0: ([(s / n if n else 0) for [n, _coconut_wildcard, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)))  #253 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #253 (line in Coconut source)

#: std :: Floating a => Fold a a
#: -- the population standard deviation
std: Fold[T.Any, float] = Fold(variance.step, variance.begin, _coconut_base_compose(variance.done, (_sqrt, 0, False)))  #257 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #257 (line in Coconut source)

#: maximum :: Ord a => Fold a (Maybe a)
maximum: Fold[T.Any, Maybe[T.Any]] = _Fold1(max)  #260 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #260 (line in Coconut source)

#: minimum :: Ord a => Fold a (Maybe a)
minimum: Fold[T.Any, Maybe[T.Any]] = _Fold1(min)  #263 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #263 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def maximumBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Fold[T.Any, Maybe[T.Any]]:  #266 (line in Coconut source)
    """
    maximumBy :: (a -> a -> Ordering) -> Fold a (Maybe a)
    -- the last one, if there are several
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(_Fold1)(lambda x, y: x if cmp(x, y) == gt else y)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy)  #266 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def minimumBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Fold[T.Any, Maybe[T.Any]]:  #274 (line in Coconut source)
    """
    minimumBy :: (a -> a -> Ordering) -> Fold a (Maybe a)
    -- the first one, if there are several
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(_Fold1)(lambda x, y: y if cmp(x, y) == gt else x)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy)  #274 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def elem(x: T.Any) -> Fold[T.Any, bool]:  #282 (line in Coconut source)
    """
    elem :: Eq a => a -> Fold a Bool
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(any)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #282 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def notElem(x: T.Any) -> Fold[T.Any, bool]:  #289 (line in Coconut source)
    """
    notElem :: Eq a => a -> Fold a Bool
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(all)((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #289 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #296 (line in Coconut source)

def find(pred: _coconut.typing.Callable[[_coconut_typevar_A_8], bool]) -> Fold[_coconut_typevar_A_8, Maybe[_coconut_typevar_A_8]]:  #296 (line in Coconut source)
    """
    find :: (a -> Bool) -> Fold a (Maybe a)
    """  #299 (line in Coconut source)
    return Fold(lambda m, x: Just(x) if not (isinstance)(m, Just) and pred(x) else m, nothing, ident)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #296 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def lookup(key: T.Any) -> Fold[(_coconut.typing.Tuple[T.Any, T.Any]), Maybe[T.Any]]:  #303 (line in Coconut source)
    """
    lookup :: Eq a => a -> Fold (a, b) (Maybe b)
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(fmap, _coconut.operator.itemgetter((1))), find(_coconut_base_compose((_coconut.operator.itemgetter((0))), ((_coconut_complex_partial(_coconut.operator.eq, {1: key}, 2, ())), 0, False))))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #303 (line in Coconut source)


def findIndex(pred: _coconut.typing.Callable[[T.Any], bool]) -> Fold[T.Any, Maybe[int]]:  #310 (line in Coconut source)
    """
    findIndex :: (a -> Bool) -> Fold a (Maybe Int)
    """  #313 (line in Coconut source)
    if TYPE_CHECKING:  #314 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0, x: ([((i + 1, Just(i) if not (isinstance)(m, Just) and pred(x) else m)) for [i, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #314 (line in Coconut source)
    else:  #314 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, x')  #314 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #314 (line in Coconut source)
            _coconut_match_check_6 = False  #314 (line in Coconut source)
            if TYPE_CHECKING:  #314 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #314 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #314 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #314 (line in Coconut source)
                i = _coconut_sentinel  #314 (line in Coconut source)
                m = _coconut_sentinel  #314 (line in Coconut source)
                x = _coconut_sentinel  #314 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #314 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #314 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #314 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #314 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #314 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_9[0]  #314 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_9[1]  #314 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #314 (line in Coconut source)
                    if not _coconut_match_kwargs:  #314 (line in Coconut source)
                        _coconut_match_check_6 = True  #314 (line in Coconut source)
            if _coconut_match_check_6:  #314 (line in Coconut source)
                i = _coconut_match_set_name_i  #314 (line in Coconut source)
                m = _coconut_match_set_name_m  #314 (line in Coconut source)
                x = _coconut_match_set_name_x  #314 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #314 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Fold((def ((i, m), x) => (i + 1, Just(i) if not m `isinstance` Just and pred(x) else m)), (0, nothing), .[1])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #314 (line in Coconut source)
            if _coconut_match_check_6 is False:  #314 (line in Coconut source)
                raise _coconut_FunctionMatchError('Fold((def ((i, m), x) => (i + 1, Just(i) if not m `isinstance` Just and pred(x) else m)), (0, nothing), .[1])', _coconut_match_args, _coconut_match_kwargs)  #314 (line in Coconut source)
            return (i + 1, Just(i) if not (isinstance)(m, Just) and pred(x) else m)  #314 (line in Coconut source)

    return Fold((((lambda _coconut_lambda_arg_0, x: ([((i + 1, Just(i) if not (isinstance)(m, Just) and pred(x) else m)) for [i, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)), (0, nothing), _coconut.operator.itemgetter((1)))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #310 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def elemIndex(x: T.Any) -> Fold[T.Any, Maybe[int]]:  #317 (line in Coconut source)
    """
    elemIndex :: Eq a => a -> Fold a (Maybe Int)
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(findIndex)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #317 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def index(i: int) -> Fold[T.Any, Maybe[T.Any]]:  #324 (line in Coconut source)
    """
    index :: Int -> Fold a (Maybe a)
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(drop)(i, head)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #324 (line in Coconut source)


genericIndex = index  #331 (line in Coconut source)

#: list :: Fold a [a]
list: Fold[T.Any, T.List[T.Any]] = Fold(_push, (), _pushed)  #334 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #334 (line in Coconut source)

#: revList :: Fold a [a]
revList: Fold[T.Any, T.List[T.Any]] = (fmap)(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), list)  #337 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #337 (line in Coconut source)

#: nub :: Ord a => Fold a [a]
nub: Fold[T.Any, T.List[T.Any]] = (fmap)(_coconut_base_compose(dict.fromkeys, (_list, 0, False)), list)  #340 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #340 (line in Coconut source)

#: eqNub :: Eq a => Fold a [a]
#: -- nub for elements that aren't hashable
eqNub: Fold[T.Any, T.List[T.Any]] = Fold(  #344 (line in Coconut source)
    lambda acc, x: acc if x in acc else (*acc, x), (), _list)  #345 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #344 (line in Coconut source)

#: set :: Ord a => Fold a (Set a)
set: Fold[T.Any, T.FrozenSet[T.Any]] = (fmap)(frozenset, list)  #349 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #349 (line in Coconut source)

hashSet = set  #351 (line in Coconut source)

#: map :: Ord a => Fold (a, b) (Map a b)
map: Fold[T.Any, T.Any] = (fmap)(_dict, list)  #354 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #354 (line in Coconut source)

hashMap = map  #356 (line in Coconut source)

#: vector :: Fold a (Vector a)
vector: Fold[T.Any, T.Tuple[T.Any, ...]] = (fmap)(tuple, list)  #359 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #359 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def groupBy(  #362 (line in Coconut source)
    key: _coconut.typing.Callable[[T.Any], T.Any],  #363 (line in Coconut source)
    f: Fold[T.Any, T.Any]  #364 (line in Coconut source)
    ) -> Fold[T.Any, T.Mapping[T.Any, T.Any]]:  #365 (line in Coconut source)
    """
    groupBy :: Ord k => (a -> k) -> Fold a b -> Fold a (Map k b)
    -- runs f on the elements with each key
    """  #369 (line in Coconut source)
    return _coconut_tail_call_of(premap)(lambda x: (key(x), x), foldByKeyMap(f))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #362 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def foldByKeyMap(f: Fold[T.Any, T.Any]) -> Fold[T.Any, T.Any]:  #373 (line in Coconut source)
    """
    foldByKeyMap :: Ord k => Fold a b -> Fold (k, a) (Map k b)
    -- runs f on the values with each key
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #378 (line in Coconut source)
        lambda pairs:  #379 (line in Coconut source)
            _coconut_frozendict({key: fold(f, vals)  #380 (line in Coconut source)
            for key, vals in collectby(_coconut.operator.itemgetter((0)), pairs, value_func=_coconut.operator.itemgetter((1))).items()}), list)  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldByKeyMap)  #373 (line in Coconut source)


foldByKeyHashMap = foldByKeyMap  #386 (line in Coconut source)


# Folds with effects:


def mapM_(func: _coconut.typing.Callable[[T.Any], T.Any]) -> FoldM[T.Any, Unit]:  #392 (line in Coconut source)
    """
    mapM_ :: Monad m => (a -> m ()) -> FoldM m a ()
    """  #395 (line in Coconut source)
    return FoldM(lambda _, x: func(x), pure(()), lambda _: pure(()))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #392 (line in Coconut source)


def sink(func: _coconut.typing.Callable[[T.Any], T.Any]) -> FoldM[T.Any, T.Any]:  #399 (line in Coconut source)
    """
    sink :: (Monoid w, Monad m) => (a -> m w) -> FoldM m a w
    """  #402 (line in Coconut source)
    return FoldM(lambda acc, x: (fmap)(lambda w: (mappend)(acc, w), func(x)), pure(mempty), pure)  #403 (line in Coconut source)


#: random :: FoldM IO a (Maybe a)
#: -- a random element, each being equally likely
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sink)  #399 (line in Coconut source)


if TYPE_CHECKING:  #408 (line in Coconut source)
    _coconut_lambda_7 = (lambda _coconut_lambda_arg_0, x: ([((fmap)(lambda i: (n + 1, Just(x) if i == 0 else m), randomRIO((0, n)))) for [n, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #409 (line in Coconut source)
else:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #408 (line in Coconut source)
    def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)
        _coconut_match_check_7 = False  #408 (line in Coconut source)
        if TYPE_CHECKING:  #408 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #408 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #408 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #408 (line in Coconut source)
            n = _coconut_sentinel  #408 (line in Coconut source)
            m = _coconut_sentinel  #408 (line in Coconut source)
            x = _coconut_sentinel  #408 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #408 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #408 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_args[0]  #408 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #408 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #408 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_11[0]  #408 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_11[1]  #408 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #408 (line in Coconut source)
                if not _coconut_match_kwargs:  #408 (line in Coconut source)
                    _coconut_match_check_7 = True  #408 (line in Coconut source)
        if _coconut_match_check_7:  #408 (line in Coconut source)
            n = _coconut_match_set_name_n  #408 (line in Coconut source)
            m = _coconut_match_set_name_m  #408 (line in Coconut source)
            x = _coconut_match_set_name_x  #408 (line in Coconut source)
        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #408 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((n, m), x) => randomRIO((0, n)) |> fmap$(i => (n + 1, Just(x) if i == 0 else m))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #408 (line in Coconut source)
        if _coconut_match_check_7 is False:  #408 (line in Coconut source)
            raise _coconut_FunctionMatchError('(def ((n, m), x) => randomRIO((0, n)) |> fmap$(i => (n + 1, Just(x) if i == 0 else m))),', _coconut_match_args, _coconut_match_kwargs)  #408 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda i: (n + 1, Just(x) if i == 0 else m), randomRIO((0, n)))  #409 (line in Coconut source)

if TYPE_CHECKING:  #408 (line in Coconut source)
    _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(IO.__pure__(m)) for [_coconut_wildcard, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #411 (line in Coconut source)
else:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #408 (line in Coconut source)
    def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)
        _coconut_match_check_8 = False  #408 (line in Coconut source)
        if TYPE_CHECKING:  #408 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #408 (line in Coconut source)
            m = _coconut_sentinel  #408 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #411 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
        if _coconut_match_args_len == 1:  #408 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_args[0]  #408 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #408 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_13[1]  #408 (line in Coconut source)
                if not _coconut_match_kwargs:  #408 (line in Coconut source)
                    _coconut_match_check_8 = True  #408 (line in Coconut source)
        if _coconut_match_check_8:  #408 (line in Coconut source)
            m = _coconut_match_set_name_m  #408 (line in Coconut source)
        if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #408 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((_, m)) => IO.__pure__(m)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #408 (line in Coconut source)
        if _coconut_match_check_8 is False:  #408 (line in Coconut source)
            raise _coconut_FunctionMatchError('(def ((_, m)) => IO.__pure__(m)),', _coconut_match_args, _coconut_match_kwargs)  #408 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(m)  #411 (line in Coconut source)

random: FoldM[T.Any, Maybe[T.Any]] = FoldM(  #408 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0, x: ([((fmap)(lambda i: (n + 1, Just(x) if i == 0 else m), randomRIO((0, n)))) for [n, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7)),  #409 (line in Coconut source)
    pure((0, nothing)),  #410 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(IO.__pure__(m)) for [_coconut_wildcard, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8)))  #411 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #408 (line in Coconut source)


def randomN(n: int) -> FoldM[T.Any, Maybe[T.List[T.Any]]]:  #415 (line in Coconut source)
    """
    randomN :: Vector v a => Int -> FoldM IO a (Maybe (v a))
    -- n random elements (reservoir sampling), if there are that many
    """  #419 (line in Coconut source)
    @_coconut_tco  #420 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #420 (line in Coconut source)
    def _coconut_where_step_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #420 (line in Coconut source)
        _coconut_match_check_9 = False  #421 (line in Coconut source)
        if TYPE_CHECKING:  #421 (line in Coconut source)
            _coconut_match_set_name_seen = _coconut_sentinel  #421 (line in Coconut source)
            _coconut_match_set_name_kept = _coconut_sentinel  #421 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #421 (line in Coconut source)
            seen = _coconut_sentinel  #421 (line in Coconut source)
            kept = _coconut_sentinel  #421 (line in Coconut source)
            x = _coconut_sentinel  #421 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #421 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #421 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #421 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_args[0]  #421 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #421 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #421 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_14[0]  #421 (line in Coconut source)
                _coconut_match_set_name_kept = _coconut_match_temp_14[1]  #421 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_15  #421 (line in Coconut source)
                if not _coconut_match_kwargs:  #421 (line in Coconut source)
                    _coconut_match_check_9 = True  #421 (line in Coconut source)
        if _coconut_match_check_9:  #421 (line in Coconut source)
            seen = _coconut_match_set_name_seen  #421 (line in Coconut source)
            kept = _coconut_match_set_name_kept  #421 (line in Coconut source)
            x = _coconut_match_set_name_x  #421 (line in Coconut source)
        if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #421 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((seen, kept), x) = (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #421 (line in Coconut source)
        if _coconut_match_check_9 is False:  #421 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((seen, kept), x) = (', _coconut_match_args, _coconut_match_kwargs)  #421 (line in Coconut source)

        if seen < n:  #422 (line in Coconut source)
            return _coconut_tail_call_of(pure)((seen + 1, (*kept, x)))  #422 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda i: (seen + 1, (*kept[:i], x, *kept[i + 1:]) if i < n else kept), randomRIO((0, seen)))  #423 (line in Coconut source)


# Working with folds:


    if TYPE_CHECKING:  #421 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_0)  # type: ignore  #421 (line in Coconut source)
        def _coconut_where_step_0(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #421 (line in Coconut source)


    if TYPE_CHECKING:  #430 (line in Coconut source)
        _coconut_lambda_9 = (lambda _coconut_lambda_arg_0: ([(IO.__pure__(Just(_list(chosen)) if len(chosen) == n else nothing)) for [_coconut_wildcard, chosen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #430 (line in Coconut source)
    else:  #430 (line in Coconut source)
        @_coconut_tco  #430 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #430 (line in Coconut source)
        def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #430 (line in Coconut source)
            _coconut_match_check_10 = False  #430 (line in Coconut source)
            if TYPE_CHECKING:  #430 (line in Coconut source)
                _coconut_match_set_name_chosen = _coconut_sentinel  #430 (line in Coconut source)
                chosen = _coconut_sentinel  #430 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #430 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #430 (line in Coconut source)
            if _coconut_match_args_len == 1:  #430 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #430 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #430 (line in Coconut source)
                    _coconut_match_set_name_chosen = _coconut_match_temp_16[1]  #430 (line in Coconut source)
                    if not _coconut_match_kwargs:  #430 (line in Coconut source)
                        _coconut_match_check_10 = True  #430 (line in Coconut source)
            if _coconut_match_check_10:  #430 (line in Coconut source)
                chosen = _coconut_match_set_name_chosen  #430 (line in Coconut source)
            if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #430 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'FoldM(step, pure((0, ())), (def ((_, chosen)) => IO.__pure__(Just(_list(chosen)) if len(chosen) == n else nothing))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #430 (line in Coconut source)
            if _coconut_match_check_10 is False:  #430 (line in Coconut source)
                raise _coconut_FunctionMatchError('FoldM(step, pure((0, ())), (def ((_, chosen)) => IO.__pure__(Just(_list(chosen)) if len(chosen) == n else nothing))) where:', _coconut_match_args, _coconut_match_kwargs)  #430 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(Just(_list(chosen)) if len(chosen) == n else nothing)  #430 (line in Coconut source)

    return FoldM(_coconut_where_step_0, pure((0, ())), (((lambda _coconut_lambda_arg_0: ([(IO.__pure__(Just(_list(chosen)) if len(chosen) == n else nothing)) for [_coconut_wildcard, chosen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_9)))  #420 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomN)  #415 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def purely(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], f: Fold[T.Any, T.Any]) -> T.Any:  #430 (line in Coconut source)
    """
    purely :: (forall x. (x -> a -> x) -> x -> (x -> b) -> r) -> Fold a b -> r
    -- for functions that take the parts of a fold:
    --  purely((*parts) => Pipes.Prelude.fold(*parts, producer), L.sum)
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(func)(f.step, f.begin, f.done)  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purely)  #430 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def purely_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: Fold[T.Any, T.Any]) -> T.Any:  #439 (line in Coconut source)
    """
    purely_ :: (forall x. (x -> a -> x) -> x -> x) -> Fold a b -> b
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(f.done)(func(f.step, f.begin))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purely_)  #439 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def impurely(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> T.Any:  #446 (line in Coconut source)
    """
    impurely :: (forall x. (x -> a -> m x) -> m x -> (x -> m b) -> r) -> FoldM m a b -> r
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(func)(f.step, f.begin, f.done)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impurely)  #446 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def impurely_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> T.Any:  #453 (line in Coconut source)
    """
    impurely_ :: Monad m => (forall x. (x -> a -> m x) -> m x -> m x) -> FoldM m a b -> m b
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of((bind))(func(f.step, f.begin), f.done)  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impurely_)  #453 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #460 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #460 (line in Coconut source)

def generalize(f: Fold[_coconut_typevar_A_9, _coconut_typevar_B_4]) -> FoldM[_coconut_typevar_A_9, _coconut_typevar_B_4]:  #460 (line in Coconut source)
    """
    generalize :: Monad m => Fold a b -> FoldM m a b
    """  #463 (line in Coconut source)
    return FoldM(_coconut_base_compose(f.step, (pure, 0, False)), pure(f.begin), _coconut_base_compose(f.done, (pure, 0, False)))  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generalize)  #460 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #467 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #467 (line in Coconut source)

def simplify(f: FoldM[_coconut_typevar_A_10, _coconut_typevar_B_5]) -> Fold[_coconut_typevar_A_10, _coconut_typevar_B_5]:  #467 (line in Coconut source)
    """
    simplify :: FoldM Identity a b -> Fold a b
    """  #470 (line in Coconut source)
    return Fold(_coconut_base_compose(f.step, (_identity, 0, False)), _identity(f.begin), _coconut_base_compose(f.done, (_identity, 0, False)))  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplify)  #467 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def _identity(m: T.Any) -> T.Any:  #474 (line in Coconut source)
    if (isinstance)(m, Identity):  #474 (line in Coconut source)
        return _coconut_tail_call_of(runIdentity)(m)  #474 (line in Coconut source)
    return m.val  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identity)  #474 (line in Coconut source)


def hoists(func: _coconut.typing.Callable[[T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #477 (line in Coconut source)
    """
    hoists :: (forall x. m x -> n x) -> FoldM m a b -> FoldM n a b
    """  #480 (line in Coconut source)
    return FoldM(_coconut_base_compose(f.step, (func, 0, False)), func(f.begin), _coconut_base_compose(f.done, (func, 0, False)))  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoists)  #477 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def lifts(f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #484 (line in Coconut source)
    """
    lifts :: (Monad m, MonadTrans t) => FoldM m a b -> FoldM (t m) a b
    """  #487 (line in Coconut source)
    return _coconut_tail_call_of(hoists)(lift, f)  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lifts)  #484 (line in Coconut source)


def duplicateM(f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #491 (line in Coconut source)
    """
    duplicateM :: Applicative m => FoldM m a b -> FoldM m a (FoldM m a b)
    -- a fold that gives a fold to go on with
    """  #495 (line in Coconut source)
    return FoldM(f.step, f.begin, lambda x: pure(FoldM(f.step, pure(x), f.done)))  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(duplicateM)  #491 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #499 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #499 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #499 (line in Coconut source)

def premap(func: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_6], f: Fold[_coconut_typevar_B_6, _coconut_typevar_R_0]) -> Fold[_coconut_typevar_A_11, _coconut_typevar_R_0]:  #499 (line in Coconut source)
    """
    premap :: (a -> b) -> Fold b r -> Fold a r
    -- fold(premap(func, f), xs) == fold(f, map(func, xs))
    """  #503 (line in Coconut source)
    return Fold(lambda acc, x: f.step(acc, func(x)), f.begin, f.done)  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(premap)  #499 (line in Coconut source)


def premapM(func: _coconut.typing.Callable[[T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #507 (line in Coconut source)
    """
    premapM :: Monad m => (a -> m b) -> FoldM m b r -> FoldM m a r
    """  #510 (line in Coconut source)
    return FoldM(lambda acc, x: (bind)(func(x), _coconut_partial(f.step, acc)), f.begin, f.done)  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(premapM)  #507 (line in Coconut source)


def postmapM(func: _coconut.typing.Callable[[T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #514 (line in Coconut source)
    """
    postmapM :: Monad m => (a -> m r) -> FoldM m x a -> FoldM m x r
    """  #517 (line in Coconut source)
    return FoldM(f.step, f.begin, lambda x: (bind)(f.done(x), func))  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postmapM)  #514 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #521 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #521 (line in Coconut source)

def prefilter(pred: _coconut.typing.Callable[[_coconut_typevar_A_12], bool], f: Fold[_coconut_typevar_A_12, _coconut_typevar_R_1]) -> Fold[_coconut_typevar_A_12, _coconut_typevar_R_1]:  #521 (line in Coconut source)
    """
    prefilter :: (a -> Bool) -> Fold a r -> Fold a r
    """  #524 (line in Coconut source)
    return Fold(lambda acc, x: f.step(acc, x) if pred(x) else acc, f.begin, f.done)  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefilter)  #521 (line in Coconut source)


def prefilterM(pred: _coconut.typing.Callable[[T.Any], T.Any], f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #528 (line in Coconut source)
    """
    prefilterM :: Monad m => (a -> m Bool) -> FoldM m a r -> FoldM m a r
    """  #531 (line in Coconut source)
    return FoldM(  #532 (line in Coconut source)
        lambda acc, x: (bind)(pred(x), (lambda ok: f.step(acc, x) if ok else pure(acc))),  #533 (line in Coconut source)
        f.begin,  #534 (line in Coconut source)
        f.done)  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefilterM)  #528 (line in Coconut source)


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
            raise _coconut_FunctionMatchError('def step((dropping, acc), x) = (True, acc) if dropping and pred(x) else (False, f.step(acc, x))', _coconut_match_args, _coconut_match_kwargs)  #545 (line in Coconut source)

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
                raise _coconut_FunctionMatchError('Fold(step, (True, f.begin), (def ((_, acc)) => f.done(acc))) where:', _coconut_match_args, _coconut_match_kwargs)  #548 (line in Coconut source)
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
            raise _coconut_FunctionMatchError('def step((left, acc), x) = (left - 1, acc) if left > 0 else (0, f.step(acc, x))', _coconut_match_args, _coconut_match_kwargs)  #554 (line in Coconut source)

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
                raise _coconut_FunctionMatchError('Fold(step, (n, f.begin), (def ((_, acc)) => f.done(acc))) where:', _coconut_match_args, _coconut_match_kwargs)  #557 (line in Coconut source)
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
            raise _coconut_FunctionMatchError('def step((left, acc), x) =', _coconut_match_args, _coconut_match_kwargs)  #562 (line in Coconut source)

        if left > 0:  #565 (line in Coconut source)
            return _coconut_tail_call_of(pure)((left - 1, acc))  #564 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda new: (0, new), f.step(acc, x))  #566 (line in Coconut source)


    if TYPE_CHECKING:  #562 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_3)  # type: ignore  #562 (line in Coconut source)
        def _coconut_where_step_3(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #562 (line in Coconut source)


    if TYPE_CHECKING:  #570 (line in Coconut source)
        _coconut_lambda_12 = (lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #570 (line in Coconut source)
    else:  #570 (line in Coconut source)
        @_coconut_tco  #570 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #570 (line in Coconut source)
        def _coconut_lambda_12(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #570 (line in Coconut source)
            _coconut_match_check_16 = False  #570 (line in Coconut source)
            if TYPE_CHECKING:  #570 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #570 (line in Coconut source)
                acc = _coconut_sentinel  #570 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #570 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #570 (line in Coconut source)
            if _coconut_match_args_len == 1:  #570 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #570 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 2):  #570 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_25[1]  #570 (line in Coconut source)
                    if not _coconut_match_kwargs:  #570 (line in Coconut source)
                        _coconut_match_check_16 = True  #570 (line in Coconut source)
            if _coconut_match_check_16:  #570 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #570 (line in Coconut source)
            if _coconut_match_check_16 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #570 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'FoldM(step, f.begin |> fmap$(acc => (n, acc)), (def ((_, acc)) => f.done(acc))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #570 (line in Coconut source)
            if _coconut_match_check_16 is False:  #570 (line in Coconut source)
                raise _coconut_FunctionMatchError('FoldM(step, f.begin |> fmap$(acc => (n, acc)), (def ((_, acc)) => f.done(acc))) where:', _coconut_match_args, _coconut_match_kwargs)  #570 (line in Coconut source)
            return _coconut_tail_call_of(f.done)(acc)  #570 (line in Coconut source)

    return FoldM(_coconut_where_step_3, (fmap)(lambda acc: (n, acc), f.begin), (((lambda _coconut_lambda_arg_0: ([(f.done(acc)) for [_coconut_wildcard, acc] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_12)))  #561 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropM)  #557 (line in Coconut source)


def either(f: Fold[T.Any, T.Any], g: Fold[T.Any, T.Any]) -> Fold[Either[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #570 (line in Coconut source)
    """
    either :: Fold a1 b1 -> Fold a2 b2 -> Fold (Either a1 a2) (b1, b2)
    -- f for what's in the Lefts, and g for what's in the Rights
    """  #574 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, e')  #575 (line in Coconut source)
    def _coconut_where_step_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #575 (line in Coconut source)
        _coconut_match_check_17 = False  #576 (line in Coconut source)
        if TYPE_CHECKING:  #576 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #576 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #576 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #576 (line in Coconut source)
            x = _coconut_sentinel  #576 (line in Coconut source)
            y = _coconut_sentinel  #576 (line in Coconut source)
            e = _coconut_sentinel  #576 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #576 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #576 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #576 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_args[0]  #576 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #576 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 2):  #576 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26[0]  #576 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_26[1]  #576 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_27  #576 (line in Coconut source)
                if not _coconut_match_kwargs:  #576 (line in Coconut source)
                    _coconut_match_check_17 = True  #576 (line in Coconut source)
        if _coconut_match_check_17:  #576 (line in Coconut source)
            x = _coconut_match_set_name_x  #576 (line in Coconut source)
            y = _coconut_match_set_name_y  #576 (line in Coconut source)
            e = _coconut_match_set_name_e  #576 (line in Coconut source)
        if _coconut_match_check_17 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #576 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((x, y), e) = (f.step(x, e.x), y) if e `isinstance` Left else (x, g.step(y, e.x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #576 (line in Coconut source)
        if _coconut_match_check_17 is False:  #576 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((x, y), e) = (f.step(x, e.x), y) if e `isinstance` Left else (x, g.step(y, e.x))', _coconut_match_args, _coconut_match_kwargs)  #576 (line in Coconut source)

        return (f.step(x, e.x), y) if (isinstance)(e, Left) else (x, g.step(y, e.x))  #576 (line in Coconut source)


    if TYPE_CHECKING:  #576 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_4)  # type: ignore  #576 (line in Coconut source)
        def _coconut_where_step_4(_coconut_match_arg_0: _coconut.typing.Any, /, e: _coconut.typing.Any): ...  #576 (line in Coconut source)


    if TYPE_CHECKING:  #579 (line in Coconut source)
        _coconut_lambda_13 = (lambda _coconut_lambda_arg_0: ([((f.done(x), g.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #579 (line in Coconut source)
    else:  #579 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #579 (line in Coconut source)
        def _coconut_lambda_13(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #579 (line in Coconut source)
            _coconut_match_check_18 = False  #579 (line in Coconut source)
            if TYPE_CHECKING:  #579 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #579 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #579 (line in Coconut source)
                x = _coconut_sentinel  #579 (line in Coconut source)
                y = _coconut_sentinel  #579 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #579 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #579 (line in Coconut source)
            if _coconut_match_args_len == 1:  #579 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #579 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 2):  #579 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28[0]  #579 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_28[1]  #579 (line in Coconut source)
                    if not _coconut_match_kwargs:  #579 (line in Coconut source)
                        _coconut_match_check_18 = True  #579 (line in Coconut source)
            if _coconut_match_check_18:  #579 (line in Coconut source)
                x = _coconut_match_set_name_x  #579 (line in Coconut source)
                y = _coconut_match_set_name_y  #579 (line in Coconut source)
            if _coconut_match_check_18 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #579 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Fold(step, (f.begin, g.begin), (def ((x, y)) => (f.done(x), g.done(y)))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #579 (line in Coconut source)
            if _coconut_match_check_18 is False:  #579 (line in Coconut source)
                raise _coconut_FunctionMatchError('Fold(step, (f.begin, g.begin), (def ((x, y)) => (f.done(x), g.done(y)))) where:', _coconut_match_args, _coconut_match_kwargs)  #579 (line in Coconut source)
            return (f.done(x), g.done(y))  #579 (line in Coconut source)

    return Fold(_coconut_where_step_4, (f.begin, g.begin), (((lambda _coconut_lambda_arg_0: ([((f.done(x), g.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_13)))  #575 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(either)  #570 (line in Coconut source)


def eitherM(f: FoldM[T.Any, T.Any], g: FoldM[T.Any, T.Any]) -> FoldM[Either[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #579 (line in Coconut source)
    """
    eitherM :: Monad m => FoldM m a1 b1 -> FoldM m a2 b2 -> FoldM m (Either a1 a2) (b1, b2)
    """  #582 (line in Coconut source)
    @_coconut_tco  #583 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, e')  #583 (line in Coconut source)
    def _coconut_where_step_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #583 (line in Coconut source)
        _coconut_match_check_19 = False  #584 (line in Coconut source)
        if TYPE_CHECKING:  #584 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #584 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #584 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #584 (line in Coconut source)
            x = _coconut_sentinel  #584 (line in Coconut source)
            y = _coconut_sentinel  #584 (line in Coconut source)
            e = _coconut_sentinel  #584 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #584 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #584 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #584 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_args[0]  #584 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #584 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 2):  #584 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_29[0]  #584 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_29[1]  #584 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_30  #584 (line in Coconut source)
                if not _coconut_match_kwargs:  #584 (line in Coconut source)
                    _coconut_match_check_19 = True  #584 (line in Coconut source)
        if _coconut_match_check_19:  #584 (line in Coconut source)
            x = _coconut_match_set_name_x  #584 (line in Coconut source)
            y = _coconut_match_set_name_y  #584 (line in Coconut source)
            e = _coconut_match_set_name_e  #584 (line in Coconut source)
        if _coconut_match_check_19 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #584 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((x, y), e) = (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #584 (line in Coconut source)
        if _coconut_match_check_19 is False:  #584 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((x, y), e) = (', _coconut_match_args, _coconut_match_kwargs)  #584 (line in Coconut source)

        if (isinstance)(e, Left):  #585 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(lambda new: (new, y), f.step(x, e.x))  #585 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda new: (x, new), g.step(y, e.x))  #586 (line in Coconut source)


    if TYPE_CHECKING:  #584 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_5)  # type: ignore  #584 (line in Coconut source)
        def _coconut_where_step_5(_coconut_match_arg_0: _coconut.typing.Any, /, e: _coconut.typing.Any): ...  #584 (line in Coconut source)


    if TYPE_CHECKING:  #590 (line in Coconut source)
        _coconut_lambda_14 = (lambda _coconut_lambda_arg_0: ([(liftA2((_coconut_comma_op), f.done(x), g.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #590 (line in Coconut source)
    else:  #590 (line in Coconut source)
        @_coconut_tco  #590 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #590 (line in Coconut source)
        def _coconut_lambda_14(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #590 (line in Coconut source)
            _coconut_match_check_20 = False  #590 (line in Coconut source)
            if TYPE_CHECKING:  #590 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #590 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #590 (line in Coconut source)
                x = _coconut_sentinel  #590 (line in Coconut source)
                y = _coconut_sentinel  #590 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #590 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #590 (line in Coconut source)
            if _coconut_match_args_len == 1:  #590 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #590 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 2):  #590 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31[0]  #590 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_31[1]  #590 (line in Coconut source)
                    if not _coconut_match_kwargs:  #590 (line in Coconut source)
                        _coconut_match_check_20 = True  #590 (line in Coconut source)
            if _coconut_match_check_20:  #590 (line in Coconut source)
                x = _coconut_match_set_name_x  #590 (line in Coconut source)
                y = _coconut_match_set_name_y  #590 (line in Coconut source)
            if _coconut_match_check_20 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #590 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'FoldM(step, liftA2((,), f.begin, g.begin), (def ((x, y)) => liftA2((,), f.done(x), g.done(y)))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #590 (line in Coconut source)
            if _coconut_match_check_20 is False:  #590 (line in Coconut source)
                raise _coconut_FunctionMatchError('FoldM(step, liftA2((,), f.begin, g.begin), (def ((x, y)) => liftA2((,), f.done(x), g.done(y)))) where:', _coconut_match_args, _coconut_match_kwargs)  #590 (line in Coconut source)
            return _coconut_tail_call_of(liftA2)((_coconut_comma_op), f.done(x), g.done(y))  #590 (line in Coconut source)

    return FoldM(_coconut_where_step_5, liftA2((_coconut_comma_op), f.begin, g.begin), (((lambda _coconut_lambda_arg_0: ([(liftA2((_coconut_comma_op), f.done(x), g.done(y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_14)))  #583 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherM)  #579 (line in Coconut source)


def nest(f: Fold[T.Any, T.Any]) -> Fold[T.Any, T.Any]:  #590 (line in Coconut source)
    """
    nest :: Applicative f => Fold a b -> Fold (f a) (f b)
    """  #593 (line in Coconut source)
    return Fold(lambda acc, m: liftA2(f.step, acc, m), pure(f.begin), _coconut_partial(fmap, f.done))  #594 (line in Coconut source)


# Folding over optics:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nest)  #590 (line in Coconut source)


def handles(l: _Optic, f: Fold[T.Any, T.Any]) -> Fold[T.Any, T.Any]:  #600 (line in Coconut source)
    """
    handles :: Handler a b -> Fold b r -> Fold a r
    -- f on the foci of an optic in each element:
    --  fold(handles(_Just, sum), [Just(1), nothing, Just(2)]) == 3
    """  #605 (line in Coconut source)
    return Fold(lambda acc, s: reduce(f.step, toListOf(l, s), acc), f.begin, f.done)  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handles)  #600 (line in Coconut source)


@_coconut_tco  #609 (line in Coconut source)
def foldOver(l: _Optic, f: Fold[T.Any, T.Any], s: T.Any) -> T.Any:  #609 (line in Coconut source)
    """
    foldOver :: Handler s a -> Fold a b -> s -> b
    """  #612 (line in Coconut source)
    return _coconut_tail_call_of(fold)(f, toListOf(l, s))  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldOver)  #609 (line in Coconut source)


class EndoM(_coconut.typing.NamedTuple("EndoM", [("appEndoM", '_coconut.typing.Callable[[T.Any], T.Any]')]), Newtype):  #616 (line in Coconut source)
    """
    newtype EndoM m a = EndoM { appEndoM :: a -> m a }
    """  #619 (line in Coconut source)

    __slots__ = ()  #616 (line in Coconut source)
    _coconut_is_data = True  #616 (line in Coconut source)
    __match_args__ = ('appEndoM',)  #616 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #616 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #616 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #616 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #616 (line in Coconut source)
    def __eq__(self, other):  #616 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #616 (line in Coconut source)
    def __hash__(self):  #616 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #616 (line in Coconut source)
    if not TYPE_CHECKING:  #616 (line in Coconut source)
        appEndoM: _coconut.typing.Callable[[T.Any], T.Any]  #616 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #616 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #616 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #616 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #616 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #616 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (appEndoM,) = _coconut.data_field_getters(1)  #616 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #616 (line in Coconut source)

    def __mappend__(self, other: EndoM) -> EndoM:  #621 (line in Coconut source)
        return EndoM(  #621 (line in Coconut source)
            lambda x: (bind)(other.appEndoM(x), self.appEndoM))  #622 (line in Coconut source)


    @staticmethod  #625 (line in Coconut source)
    def __mempty__() -> EndoM:  #626 (line in Coconut source)
        return EndoM(pure)  #626 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('appEndoM',))  #626 (line in Coconut source)

def handlesM(l: _Optic, f: FoldM[T.Any, T.Any]) -> FoldM[T.Any, T.Any]:  #629 (line in Coconut source)
    """
    handlesM :: Monad m => HandlerM m a b -> FoldM m b r -> FoldM m a r
    """  #632 (line in Coconut source)
    return FoldM(lambda acc, s: foldlM(f.step, acc, toListOf(l, s)), f.begin, f.done)  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handlesM)  #629 (line in Coconut source)


@_coconut_tco  #636 (line in Coconut source)
def foldOverM(l: _Optic, f: FoldM[T.Any, T.Any], s: T.Any) -> T.Any:  #636 (line in Coconut source)
    """
    foldOverM :: Monad m => HandlerM m s a -> FoldM m a b -> s -> m b
    """  #639 (line in Coconut source)
    return _coconut_tail_call_of(foldM)(f, toListOf(l, s))  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldOverM)  #636 (line in Coconut source)


__all__ = [  #643 (line in Coconut source)
    "folded",  #644 (line in Coconut source)
    "filtered",  #645 (line in Coconut source)
    "Fold",  #646 (line in Coconut source)
    "FoldM",  #647 (line in Coconut source)
    "fold",  #648 (line in Coconut source)
    "foldM",  #649 (line in Coconut source)
    "scan",  #650 (line in Coconut source)
    "prescan",  #651 (line in Coconut source)
    "postscan",  #652 (line in Coconut source)
    "_Fold1",  #653 (line in Coconut source)
    "mconcat",  #654 (line in Coconut source)
    "foldMap",  #655 (line in Coconut source)
    "head",  #656 (line in Coconut source)
    "last",  #657 (line in Coconut source)
    "lastDef",  #658 (line in Coconut source)
    "lastN",  #659 (line in Coconut source)
    "null",  #660 (line in Coconut source)
    "length",  #661 (line in Coconut source)
    "genericLength",  #662 (line in Coconut source)
    "and_",  #663 (line in Coconut source)
    "or_",  #664 (line in Coconut source)
    "all",  #665 (line in Coconut source)
    "any",  #666 (line in Coconut source)
    "sum",  #667 (line in Coconut source)
    "product",  #668 (line in Coconut source)
    "mean",  #669 (line in Coconut source)
    "variance",  #670 (line in Coconut source)
    "std",  #671 (line in Coconut source)
    "maximum",  #672 (line in Coconut source)
    "minimum",  #673 (line in Coconut source)
    "maximumBy",  #674 (line in Coconut source)
    "minimumBy",  #675 (line in Coconut source)
    "elem",  #676 (line in Coconut source)
    "notElem",  #677 (line in Coconut source)
    "find",  #678 (line in Coconut source)
    "lookup",  #679 (line in Coconut source)
    "findIndex",  #680 (line in Coconut source)
    "elemIndex",  #681 (line in Coconut source)
    "index",  #682 (line in Coconut source)
    "genericIndex",  #683 (line in Coconut source)
    "list",  #684 (line in Coconut source)
    "revList",  #685 (line in Coconut source)
    "nub",  #686 (line in Coconut source)
    "eqNub",  #687 (line in Coconut source)
    "set",  #688 (line in Coconut source)
    "hashSet",  #689 (line in Coconut source)
    "map",  #690 (line in Coconut source)
    "hashMap",  #691 (line in Coconut source)
    "vector",  #692 (line in Coconut source)
    "groupBy",  #693 (line in Coconut source)
    "foldByKeyMap",  #694 (line in Coconut source)
    "foldByKeyHashMap",  #695 (line in Coconut source)
    "mapM_",  #696 (line in Coconut source)
    "sink",  #697 (line in Coconut source)
    "random",  #698 (line in Coconut source)
    "randomN",  #699 (line in Coconut source)
    "purely",  #700 (line in Coconut source)
    "purely_",  #701 (line in Coconut source)
    "impurely",  #702 (line in Coconut source)
    "impurely_",  #703 (line in Coconut source)
    "generalize",  #704 (line in Coconut source)
    "simplify",  #705 (line in Coconut source)
    "hoists",  #706 (line in Coconut source)
    "lifts",  #707 (line in Coconut source)
    "duplicateM",  #708 (line in Coconut source)
    "premap",  #709 (line in Coconut source)
    "premapM",  #710 (line in Coconut source)
    "postmapM",  #711 (line in Coconut source)
    "prefilter",  #712 (line in Coconut source)
    "prefilterM",  #713 (line in Coconut source)
    "predropWhile",  #714 (line in Coconut source)
    "drop",  #715 (line in Coconut source)
    "dropM",  #716 (line in Coconut source)
    "either",  #717 (line in Coconut source)
    "eitherM",  #718 (line in Coconut source)
    "nest",  #719 (line in Coconut source)
    "handles",  #720 (line in Coconut source)
    "foldOver",  #721 (line in Coconut source)
    "EndoM",  #722 (line in Coconut source)
    "handlesM",  #723 (line in Coconut source)
    "foldOverM"]  #724 (line in Coconut source)
