#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x13413884

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/Control/Arrow.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Arrow: arrows, for functions, Kleisli arrows, and your own types.

A function is an arrow, and so is Kleisli(f), for a function f :: a -> m b
that returns an action:

    count = Kleisli(path => readFile(path)) `andThen` words `andThen` len
    unIO(count.runKleisli("notes.txt"))

As that shows, a function used with another kind of arrow stands for arr of
itself, so arr is only needed to say what's meant.

A type is an Arrow if it has the methods __arr__(func) (a static method),
__andThen__(self, other), and __first__(self). It's an ArrowChoice with
__left__(self), an ArrowLoop with __loop__(self), an ArrowApply with a
static __app__(), and an ArrowZero and ArrowPlus with a static __empty__()
and __alt__(self, other), which are also Alternative's methods. Everything
else here is defined in terms of those.

Haskell's (>>>) and (<<<) are andThen and dot from Control.Category (>>> is
the Monad operator here), or Coconut's ..> and <.. for functions.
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



if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #24 (line in Coconut source)

from prelude.base.instances import defines  #26 (line in Coconut source)
from prelude.base.instances import method  #26 (line in Coconut source)
from prelude.base.instances import noInstance  #26 (line in Coconut source)
from prelude.base.classes import Monadic  #27 (line in Coconut source)
from prelude.base.classes import fmap  #27 (line in Coconut source)
from prelude.base.classes import pure  #27 (line in Coconut source)
from prelude.base.classes import empty  #27 (line in Coconut source)
from prelude.base.classes import alt  #27 (line in Coconut source)
from prelude.base.classes import kleisli  #27 (line in Coconut source)
from prelude.base.types import _Knot  #28 (line in Coconut source)
from prelude.base.types import Either  #28 (line in Coconut source)
from prelude.base.types import Left  #28 (line in Coconut source)
from prelude.base.types import Right  #28 (line in Coconut source)
from prelude.base.types import either  #28 (line in Coconut source)
from prelude.base.types import swap  #28 (line in Coconut source)
from prelude.Control.Category import andThen  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Control.Category import dot  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Control.Category import liftArrow  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Control.Category import SupportsAndThen  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Control.Category import _is_arrow  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Control.Monad.Fix import mfix  #30 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #66 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_Kleisli(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #33 (line in Coconut source)
        __match_args__ = ('runKleisli',)  #33 (line in Coconut source)
        def __new__(cls, runKleisli: '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]') -> 'Kleisli[_coconut_typevar_A_0, _coconut.typing.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def runKleisli(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_Kleisli(_coconut.typing.NamedTuple("Kleisli", [("runKleisli", '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class Kleisli(_coconut_data_fields_Kleisli[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #33 (line in Coconut source)
    """
    newtype Kleisli m a b = Kleisli {runKleisli :: a -> m b}
    -- the arrows of a Monad (and of an Alternative or a MonadFix, for the
    --  ArrowPlus and ArrowLoop functions)
    """  #38 (line in Coconut source)

    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('runKleisli',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        runKleisli: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runKleisli,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

    if TYPE_CHECKING:  #40 (line in Coconut source)
        @staticmethod  #40 (line in Coconut source)
        @_coconut_tco  #40 (line in Coconut source)
        def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Kleisli[T.Any, T.Any]:  #40 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        @staticmethod  #40 (line in Coconut source)
        @_coconut_tco  #41 (line in Coconut source)
        @_coconut_match_params('0 func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'Kleisli[T.Any, T.Any]'}, classdict=_coconut.locals())  #41 (line in Coconut source)
        def __arr__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #41 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #41 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #41 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #41 (line in Coconut source)
            if TYPE_CHECKING:  #41 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #41 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #41 (line in Coconut source)
            if not _coconut_match_check_0:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #44 (line in Coconut source)
                if TYPE_CHECKING:  #44 (line in Coconut source)
                    func = _coconut_sentinel  #44 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #44 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_0  #44 (line in Coconut source)
                    if not _coconut_match_kwargs:  #44 (line in Coconut source)
                        _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #44 (line in Coconut source)
                        func = _coconut_match_set_name_func  #44 (line in Coconut source)
                if _coconut_match_check_0 and not (func is app):  #44 (line in Coconut source)
                    _coconut_match_check_0 = False  #44 (line in Coconut source)

                if _coconut_match_check_0:  #44 (line in Coconut source)

                        if TYPE_CHECKING:  #44 (line in Coconut source)
                            assert func is app  #44 (line in Coconut source)
                        return _coconut_tail_call_of(Kleisli.__app__)()  #44 (line in Coconut source)

            if not _coconut_match_check_0:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #45 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #45 (line in Coconut source)
                if TYPE_CHECKING:  #45 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #45 (line in Coconut source)
                    func = _coconut_sentinel  #45 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #45 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_1  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #45 (line in Coconut source)
                        func = _coconut_match_set_name_func  #45 (line in Coconut source)

                if _coconut_match_check_0:  #45 (line in Coconut source)

                        return Kleisli(_coconut_base_compose(func, (pure, 0, False)))  #45 (line in Coconut source)


            if _coconut_match_check_0 is False:  #41 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __arr__:', _coconut_match_args)  #41 (line in Coconut source)




    def __andThen__(self, other: Kleisli[_coconut_typevar_B_0, _coconut_typevar_C_0]) -> Kleisli[_coconut_typevar_A_0, _coconut_typevar_C_0]:  #47 (line in Coconut source)
        return Kleisli(kleisli(self.runKleisli, other.runKleisli))  #48 (line in Coconut source)


    def __first__(self) -> Kleisli[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any]), (_coconut.typing.Tuple[_coconut_typevar_B_0, T.Any])]:  #50 (line in Coconut source)
        if TYPE_CHECKING:  #51 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda y: (y, z), self.runKleisli(x))) for [x, z] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #51 (line in Coconut source)
        else:  #51 (line in Coconut source)
            @_coconut_tco  #51 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #51 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
                _coconut_match_check_1 = False  #51 (line in Coconut source)
                _coconut_match_temp_2 = False  #51 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #51 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_sentinel  #51 (line in Coconut source)
                if TYPE_CHECKING:  #51 (line in Coconut source)
                    x = _coconut_sentinel  #51 (line in Coconut source)
                    z = _coconut_sentinel  #51 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #51 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #51 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #51 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
                if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #51 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #51 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #51 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #51 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_3[1]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_1 = True  #51 (line in Coconut source)
                if _coconut_match_check_1:  #51 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #51 (line in Coconut source)
                        x = _coconut_match_set_name_x  #51 (line in Coconut source)
                    if _coconut_match_set_name_z is not _coconut_sentinel:  #51 (line in Coconut source)
                        z = _coconut_match_set_name_z  #51 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_2):  #51 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Kleisli(def ((x, z)) => fmap(y => (y, z), self.runKleisli(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)
                if _coconut_match_check_1 is False:  #51 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Kleisli(def ((x, z)) => fmap(y => (y, z), self.runKleisli(x)))', _coconut_match_args)  #51 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(lambda y: (y, z), self.runKleisli(x))  #51 (line in Coconut source)

        return Kleisli(((lambda _coconut_lambda_arg_0: ([(fmap(lambda y: (y, z), self.runKleisli(x))) for [x, z] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #51 (line in Coconut source)


    def __left__(self) -> Kleisli[Either[_coconut_typevar_A_0, T.Any], Either[_coconut_typevar_B_0, T.Any]]:  #53 (line in Coconut source)
        return Kleisli(_coconut_lambda_partial(either, lambda x: fmap(Left, self.runKleisli(x)), _coconut_base_compose(Right, (pure, 0, False))))  #54 (line in Coconut source)


    def __loop__(self) -> Kleisli[T.Any, T.Any]:  #56 (line in Coconut source)
        _coconut_where_run_0: T.Any = self.runKleisli  #58 (line in Coconut source)

        return Kleisli(lambda x: fmap(_coconut.operator.itemgetter((0)), mfix(lambda result: _coconut_where_run_0((x, lambda: result()[1])))))  #57 (line in Coconut source)


    @staticmethod  #60 (line in Coconut source)
    def __app__() -> Kleisli[T.Any, T.Any]:  #61 (line in Coconut source)
        if TYPE_CHECKING:  #61 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(f.runKleisli(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #61 (line in Coconut source)
        else:  #61 (line in Coconut source)
            @_coconut_tco  #61 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #61 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)
                _coconut_match_check_2 = False  #61 (line in Coconut source)
                _coconut_match_temp_4 = False  #61 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #61 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #61 (line in Coconut source)
                if TYPE_CHECKING:  #61 (line in Coconut source)
                    f = _coconut_sentinel  #61 (line in Coconut source)
                    x = _coconut_sentinel  #61 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #61 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #61 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #61 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
                if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #61 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #61 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)  #61 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_5[0]  #61 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[1]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_2 = True  #61 (line in Coconut source)
                if _coconut_match_check_2:  #61 (line in Coconut source)
                    if _coconut_match_set_name_f is not _coconut_sentinel:  #61 (line in Coconut source)
                        f = _coconut_match_set_name_f  #61 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #61 (line in Coconut source)
                        x = _coconut_match_set_name_x  #61 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_4):  #61 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __app__() -> Kleisli[T.Any, T.Any] = Kleisli(def ((f, x)) => f.runKleisli(x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #61 (line in Coconut source)
                if _coconut_match_check_2 is False:  #61 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __app__() -> Kleisli[T.Any, T.Any] = Kleisli(def ((f, x)) => f.runKleisli(x))', _coconut_match_args)  #61 (line in Coconut source)
                return _coconut_tail_call_of(f.runKleisli)(x)  #61 (line in Coconut source)

        return Kleisli(((lambda _coconut_lambda_arg_0: ([(f.runKleisli(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #61 (line in Coconut source)


    @staticmethod  #63 (line in Coconut source)
    def __empty__() -> Kleisli[T.Any, T.Any]:  #64 (line in Coconut source)
        return Kleisli(const(empty))  #64 (line in Coconut source)


    def __alt__(self, other: Kleisli[_coconut_typevar_A_0, _coconut_typevar_C_1]) -> Kleisli[_coconut_typevar_A_0, _coconut.typing.Union[_coconut_typevar_B_0, _coconut_typevar_C_1]]:  #66 (line in Coconut source)
        return Kleisli(lambda x: (alt)(self.runKleisli(x), other.runKleisli(x)))  #67 (line in Coconut source)


# Arrow:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runKleisli',))  #67 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #73 (line in Coconut source)

def arr(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]:  #73 (line in Coconut source)
    """
    arr :: Arrow a => (b -> c) -> a b c
    -- the identity, since a function is an arrow, and is lifted into any
    --  other arrow that it's used with
    """  #78 (line in Coconut source)
    return func  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arr)  #73 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #82 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #82 (line in Coconut source)
    _coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #82 (line in Coconut source)
    @_coconut.typing.overload  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def first(func: Kleisli[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> Kleisli[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_C_2]), (_coconut.typing.Tuple[_coconut_typevar_B_2, _coconut_typevar_C_2])]:  #82 (line in Coconut source)
        """
    first :: Arrow a => a b c -> a (b, d) (c, d)
    """  #82 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #82 (line in Coconut source)
    @_coconut.typing.overload  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def first(func: SupportsAndThen) -> T.Any:  #82 (line in Coconut source)
        """
    first :: Arrow a => a b c -> a (b, d) (c, d)
    """  #82 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #82 (line in Coconut source)
    @_coconut.typing.overload  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def first(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_2]) -> _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_C_2])], (_coconut.typing.Tuple[_coconut_typevar_B_2, _coconut_typevar_C_2])]:  #82 (line in Coconut source)
        """
    first :: Arrow a => a b c -> a (b, d) (c, d)
    """  #82 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def first(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
        """
    first :: Arrow a => a b c -> a (b, d) (c, d)
    """  #82 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    @_coconut_match_params('0 func')  #85 (line in Coconut source)
    def first(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
        """
    first :: Arrow a => a b c -> a (b, d) (c, d)
    """  #82 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #82 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #82 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #82 (line in Coconut source)
        if TYPE_CHECKING:  #82 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #82 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #82 (line in Coconut source)
        if not _coconut_match_check_3:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                func = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #89 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_3 = True  #89 (line in Coconut source)
            if _coconut_match_check_3:  #89 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #89 (line in Coconut source)
                    func = _coconut_match_set_name_func  #89 (line in Coconut source)
            if _coconut_match_check_3 and not ((defines)(func, "__first__")):  #89 (line in Coconut source)
                _coconut_match_check_3 = False  #89 (line in Coconut source)

            if _coconut_match_check_3:  #89 (line in Coconut source)

                    if TYPE_CHECKING:  #89 (line in Coconut source)
                        assert (defines)(func, "__first__")  #89 (line in Coconut source)
                    return _coconut_tail_call_of(method(func, "__first__"))()  #89 (line in Coconut source)

        if not _coconut_match_check_3:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                func = _coconut_sentinel  #90 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #90 (line in Coconut source)
                if (_is_arrow)(_coconut_match_temp_7):  #90 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_7  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_3 = True  #90 (line in Coconut source)
            if _coconut_match_check_3:  #90 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #90 (line in Coconut source)
                    func = _coconut_match_set_name_func  #90 (line in Coconut source)

            if _coconut_match_check_3:  #90 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Arrow", func)  #90 (line in Coconut source)

        if not _coconut_match_check_3:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #91 (line in Coconut source)
                func = _coconut_sentinel  #91 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #91 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_3 = True  #91 (line in Coconut source)
            if _coconut_match_check_3:  #91 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #91 (line in Coconut source)
                    func = _coconut_match_set_name_func  #91 (line in Coconut source)

            if _coconut_match_check_3:  #91 (line in Coconut source)

                    @_coconut_match_params('1 _coconut_match_arg_0')  #92 (line in Coconut source)
                    def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)
                        _coconut_match_check_4 = False  #92 (line in Coconut source)
                        _coconut_match_temp_9 = False  #92 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #92 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #92 (line in Coconut source)
                        if TYPE_CHECKING:  #92 (line in Coconut source)
                            x = _coconut_sentinel  #92 (line in Coconut source)
                            y = _coconut_sentinel  #92 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #92 (line in Coconut source)
                        if _coconut_match_first_arg is not _coconut_sentinel:  #92 (line in Coconut source)
                            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #92 (line in Coconut source)
                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_args[0]  #92 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_10, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #92 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)  #92 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_10[0]  #92 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_10[1]  #92 (line in Coconut source)
                                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                    _coconut_match_check_4 = True  #92 (line in Coconut source)
                        if _coconut_match_check_4:  #92 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #92 (line in Coconut source)
                                x = _coconut_match_set_name_x  #92 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #92 (line in Coconut source)
                                y = _coconut_match_set_name_y  #92 (line in Coconut source)
                        if _coconut_match_check_4 and (_coconut_match_temp_9):  #92 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func) = def ((x, y)) => (func(x), y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #92 (line in Coconut source)
                        if _coconut_match_check_4 is False:  #92 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(func) = def ((x, y)) => (func(x), y)', _coconut_match_args)  #92 (line in Coconut source)
                        return (func(x), y)  #92 (line in Coconut source)

                    return _coconut_lambda_2  #91 (line in Coconut source)



        if _coconut_match_check_3 is False:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def first[A, B, C]:', _coconut_match_args)  #82 (line in Coconut source)




if TYPE_CHECKING:  #94 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #94 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #94 (line in Coconut source)
    _coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #94 (line in Coconut source)
    @_coconut.typing.overload  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def second(func: Kleisli[_coconut_typevar_A_3, _coconut_typevar_B_3]) -> Kleisli[(_coconut.typing.Tuple[_coconut_typevar_C_3, _coconut_typevar_A_3]), (_coconut.typing.Tuple[_coconut_typevar_C_3, _coconut_typevar_B_3])]:  #94 (line in Coconut source)
        """
    second :: Arrow a => a b c -> a (d, b) (d, c)
    """  #94 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #94 (line in Coconut source)
    @_coconut.typing.overload  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def second(func: SupportsAndThen) -> T.Any:  #94 (line in Coconut source)
        """
    second :: Arrow a => a b c -> a (d, b) (d, c)
    """  #94 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #94 (line in Coconut source)
    @_coconut.typing.overload  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def second(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_3]) -> _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_C_3, _coconut_typevar_A_3])], (_coconut.typing.Tuple[_coconut_typevar_C_3, _coconut_typevar_B_3])]:  #94 (line in Coconut source)
        """
    second :: Arrow a => a b c -> a (d, b) (d, c)
    """  #94 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def second(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        """
    second :: Arrow a => a b c -> a (d, b) (d, c)
    """  #94 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    @_coconut_match_params('0 func')  #97 (line in Coconut source)
    def second(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        """
    second :: Arrow a => a b c -> a (d, b) (d, c)
    """  #94 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #94 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #94 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #94 (line in Coconut source)
        if TYPE_CHECKING:  #94 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #94 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #94 (line in Coconut source)
        if not _coconut_match_check_5:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                func = _coconut_sentinel  #101 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #101 (line in Coconut source)
                if (_is_arrow)(_coconut_match_temp_11):  #101 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_11  #101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                        _coconut_match_check_5 = True  #101 (line in Coconut source)
            if _coconut_match_check_5:  #101 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #101 (line in Coconut source)
                    func = _coconut_match_set_name_func  #101 (line in Coconut source)

            if _coconut_match_check_5:  #101 (line in Coconut source)

                    return _coconut_tail_call_of((andThen))((andThen)(swap, first(func)), swap)  #101 (line in Coconut source)

        if not _coconut_match_check_5:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #102 (line in Coconut source)
                func = _coconut_sentinel  #102 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #102 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_12  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_5 = True  #102 (line in Coconut source)
            if _coconut_match_check_5:  #102 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #102 (line in Coconut source)
                    func = _coconut_match_set_name_func  #102 (line in Coconut source)

            if _coconut_match_check_5:  #102 (line in Coconut source)

                    @_coconut_match_params('1 _coconut_match_arg_0')  #103 (line in Coconut source)
                    def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
                        _coconut_match_check_6 = False  #103 (line in Coconut source)
                        _coconut_match_temp_13 = False  #103 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #103 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #103 (line in Coconut source)
                        if TYPE_CHECKING:  #103 (line in Coconut source)
                            x = _coconut_sentinel  #103 (line in Coconut source)
                            y = _coconut_sentinel  #103 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #103 (line in Coconut source)
                        if _coconut_match_first_arg is not _coconut_sentinel:  #103 (line in Coconut source)
                            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #103 (line in Coconut source)
                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_args[0]  #103 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_14, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #103 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)  #103 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_14[0]  #103 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_14[1]  #103 (line in Coconut source)
                                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                                    _coconut_match_check_6 = True  #103 (line in Coconut source)
                        if _coconut_match_check_6:  #103 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #103 (line in Coconut source)
                                x = _coconut_match_set_name_x  #103 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #103 (line in Coconut source)
                                y = _coconut_match_set_name_y  #103 (line in Coconut source)
                        if _coconut_match_check_6 and (_coconut_match_temp_13):  #103 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func) = def ((x, y)) => (x, func(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #103 (line in Coconut source)
                        if _coconut_match_check_6 is False:  #103 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(func) = def ((x, y)) => (x, func(y))', _coconut_match_args)  #103 (line in Coconut source)
                        return (x, func(y))  #103 (line in Coconut source)

                    return _coconut_lambda_3  #102 (line in Coconut source)



        if _coconut_match_check_5 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def second[A, B, C]:', _coconut_match_args)  #94 (line in Coconut source)




if TYPE_CHECKING:  #105 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #105 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #105 (line in Coconut source)
    _coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #105 (line in Coconut source)
    _coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #105 (line in Coconut source)
    @_coconut.typing.overload  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def split(f: SupportsAndThen, g: T.Any) -> T.Any:  #105 (line in Coconut source)
        """
    (***) :: Arrow a => a b c -> a b' c' -> a (b, b') (c, c')
    -- for functions, Coconut's lift_apart((,))(f, g), applied to a pair
    """  #105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #105 (line in Coconut source)
    @_coconut.typing.overload  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def split(f: T.Any, g: SupportsAndThen) -> T.Any:  #105 (line in Coconut source)
        """
    (***) :: Arrow a => a b c -> a b' c' -> a (b, b') (c, c')
    -- for functions, Coconut's lift_apart((,))(f, g), applied to a pair
    """  #105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #105 (line in Coconut source)
    @_coconut.typing.overload  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def split(f: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_4], g: _coconut.typing.Callable[[_coconut_typevar_C_4], _coconut_typevar_D_0]) -> _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_C_4])], (_coconut.typing.Tuple[_coconut_typevar_B_4, _coconut_typevar_D_0])]:  #105 (line in Coconut source)
        """
    (***) :: Arrow a => a b c -> a b' c' -> a (b, b') (c, c')
    -- for functions, Coconut's lift_apart((,))(f, g), applied to a pair
    """  #105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def split(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """
    (***) :: Arrow a => a b c -> a b' c' -> a (b, b') (c, c')
    -- for functions, Coconut's lift_apart((,))(f, g), applied to a pair
    """  #105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('0 f, g')  #109 (line in Coconut source)
    def split(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """
    (***) :: Arrow a => a b c -> a b' c' -> a (b, b') (c, c')
    -- for functions, Coconut's lift_apart((,))(f, g), applied to a pair
    """  #105 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #105 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #105 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #105 (line in Coconut source)
        if TYPE_CHECKING:  #105 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #105 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #105 (line in Coconut source)
        if not _coconut_match_check_7:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #113 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #113 (line in Coconut source)
            if TYPE_CHECKING:  #113 (line in Coconut source)
                f = _coconut_sentinel  #113 (line in Coconut source)
                g = _coconut_sentinel  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #113 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #113 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_15  #113 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_16  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_7 = True  #113 (line in Coconut source)
            if _coconut_match_check_7:  #113 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #113 (line in Coconut source)
                    f = _coconut_match_set_name_f  #113 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #113 (line in Coconut source)
                    g = _coconut_match_set_name_g  #113 (line in Coconut source)
            if _coconut_match_check_7 and not (_is_arrow(f) or _is_arrow(g)):  #113 (line in Coconut source)
                _coconut_match_check_7 = False  #113 (line in Coconut source)

            if _coconut_match_check_7:  #113 (line in Coconut source)

                    if TYPE_CHECKING:  #113 (line in Coconut source)
                        assert _is_arrow(f) or _is_arrow(g)  #113 (line in Coconut source)
                    return _coconut_tail_call_of((andThen))(first(liftArrow(f, g)), second(liftArrow(g, f)))  #113 (line in Coconut source)

        if not _coconut_match_check_7:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #114 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #114 (line in Coconut source)
                f = _coconut_sentinel  #114 (line in Coconut source)
                g = _coconut_sentinel  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #114 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #114 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_17  #114 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_18  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_7 = True  #114 (line in Coconut source)
            if _coconut_match_check_7:  #114 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #114 (line in Coconut source)
                    f = _coconut_match_set_name_f  #114 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #114 (line in Coconut source)
                    g = _coconut_match_set_name_g  #114 (line in Coconut source)

            if _coconut_match_check_7:  #114 (line in Coconut source)

                    return lambda pair: (lift_apart((_coconut_comma_op), f, g))(*pair)  #114 (line in Coconut source)



        if _coconut_match_check_7 is False:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def split[A, B, C, D]:', _coconut_match_args)  #105 (line in Coconut source)




if TYPE_CHECKING:  #117 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #117 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #117 (line in Coconut source)
    _coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #117 (line in Coconut source)
    @_coconut.typing.overload  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def fanout(f: SupportsAndThen, g: T.Any) -> T.Any:  #117 (line in Coconut source)
        """
    (&&&) :: Arrow a => a b c -> a b c' -> a b (c, c')
    -- for functions, Coconut's lift((,))(f, g)
    """  #117 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #117 (line in Coconut source)
    @_coconut.typing.overload  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def fanout(f: T.Any, g: SupportsAndThen) -> T.Any:  #117 (line in Coconut source)
        """
    (&&&) :: Arrow a => a b c -> a b c' -> a b (c, c')
    -- for functions, Coconut's lift((,))(f, g)
    """  #117 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #117 (line in Coconut source)
    @_coconut.typing.overload  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def fanout(f: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_B_5], g: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_C_5]) -> _coconut.typing.Callable[[_coconut_typevar_A_5], (_coconut.typing.Tuple[_coconut_typevar_B_5, _coconut_typevar_C_5])]:  #117 (line in Coconut source)
        """
    (&&&) :: Arrow a => a b c -> a b c' -> a b (c, c')
    -- for functions, Coconut's lift((,))(f, g)
    """  #117 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def fanout(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """
    (&&&) :: Arrow a => a b c -> a b c' -> a b (c, c')
    -- for functions, Coconut's lift((,))(f, g)
    """  #117 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    @_coconut_match_params('0 f, g')  #121 (line in Coconut source)
    def fanout(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """
    (&&&) :: Arrow a => a b c -> a b c' -> a b (c, c')
    -- for functions, Coconut's lift((,))(f, g)
    """  #117 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #117 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #117 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #117 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #117 (line in Coconut source)
        if not _coconut_match_check_8:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #125 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                f = _coconut_sentinel  #125 (line in Coconut source)
                g = _coconut_sentinel  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #125 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #125 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_19  #125 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_20  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_8 = True  #125 (line in Coconut source)
            if _coconut_match_check_8:  #125 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #125 (line in Coconut source)
                    f = _coconut_match_set_name_f  #125 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #125 (line in Coconut source)
                    g = _coconut_match_set_name_g  #125 (line in Coconut source)
            if _coconut_match_check_8 and not (_is_arrow(f) or _is_arrow(g)):  #125 (line in Coconut source)
                _coconut_match_check_8 = False  #125 (line in Coconut source)

            if _coconut_match_check_8:  #125 (line in Coconut source)

                    if TYPE_CHECKING:  #125 (line in Coconut source)
                        assert _is_arrow(f) or _is_arrow(g)  #125 (line in Coconut source)
                    return _coconut_tail_call_of((andThen))((lambda x: (x, x)), split(f, g))  #125 (line in Coconut source)

        if not _coconut_match_check_8:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #126 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #126 (line in Coconut source)
                f = _coconut_sentinel  #126 (line in Coconut source)
                g = _coconut_sentinel  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #126 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #126 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_21  #126 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_22  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_8 = True  #126 (line in Coconut source)
            if _coconut_match_check_8:  #126 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #126 (line in Coconut source)
                    f = _coconut_match_set_name_f  #126 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #126 (line in Coconut source)
                    g = _coconut_match_set_name_g  #126 (line in Coconut source)

            if _coconut_match_check_8:  #126 (line in Coconut source)

                    return lift((_coconut_comma_op), f, g)  #126 (line in Coconut source)


#: returnA :: Arrow a => a b b

        if _coconut_match_check_8 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fanout[A, B, C]:', _coconut_match_args)  #117 (line in Coconut source)




returnA = ident  #130 (line in Coconut source)


# ArrowChoice:


if TYPE_CHECKING:  #136 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #136 (line in Coconut source)
    _coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #136 (line in Coconut source)
    _coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #136 (line in Coconut source)
    @_coconut.typing.overload  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def left(func: Kleisli[_coconut_typevar_A_6, _coconut_typevar_B_6]) -> Kleisli[Either[_coconut_typevar_A_6, _coconut_typevar_C_6], Either[_coconut_typevar_B_6, _coconut_typevar_C_6]]:  #136 (line in Coconut source)
        """
    left :: ArrowChoice a => a b c -> a (Either b d) (Either c d)
    """  #136 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #136 (line in Coconut source)
    @_coconut.typing.overload  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def left(func: SupportsAndThen) -> T.Any:  #136 (line in Coconut source)
        """
    left :: ArrowChoice a => a b c -> a (Either b d) (Either c d)
    """  #136 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #136 (line in Coconut source)
    @_coconut.typing.overload  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def left(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_6]) -> _coconut.typing.Callable[[Either[_coconut_typevar_A_6, _coconut_typevar_C_6]], Either[_coconut_typevar_B_6, _coconut_typevar_C_6]]:  #136 (line in Coconut source)
        """
    left :: ArrowChoice a => a b c -> a (Either b d) (Either c d)
    """  #136 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def left(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
        """
    left :: ArrowChoice a => a b c -> a (Either b d) (Either c d)
    """  #136 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_match_params('0 func')  #139 (line in Coconut source)
    def left(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
        """
    left :: ArrowChoice a => a b c -> a (Either b d) (Either c d)
    """  #136 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #136 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #136 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #136 (line in Coconut source)
        if TYPE_CHECKING:  #136 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #136 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #136 (line in Coconut source)
        if not _coconut_match_check_9:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                func = _coconut_sentinel  #143 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #143 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_23  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_9 = True  #143 (line in Coconut source)
            if _coconut_match_check_9:  #143 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #143 (line in Coconut source)
                    func = _coconut_match_set_name_func  #143 (line in Coconut source)
            if _coconut_match_check_9 and not ((defines)(func, "__left__")):  #143 (line in Coconut source)
                _coconut_match_check_9 = False  #143 (line in Coconut source)

            if _coconut_match_check_9:  #143 (line in Coconut source)

                    if TYPE_CHECKING:  #143 (line in Coconut source)
                        assert (defines)(func, "__left__")  #143 (line in Coconut source)
                    return _coconut_tail_call_of(method(func, "__left__"))()  #143 (line in Coconut source)

        if not _coconut_match_check_9:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                func = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #144 (line in Coconut source)
                if (_is_arrow)(_coconut_match_temp_24):  #144 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_24  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_9 = True  #144 (line in Coconut source)
            if _coconut_match_check_9:  #144 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #144 (line in Coconut source)
                    func = _coconut_match_set_name_func  #144 (line in Coconut source)

            if _coconut_match_check_9:  #144 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("ArrowChoice", func)  #144 (line in Coconut source)

        if not _coconut_match_check_9:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
                func = _coconut_sentinel  #145 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #145 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_25  #145 (line in Coconut source)
                if not _coconut_match_kwargs:  #145 (line in Coconut source)
                    _coconut_match_check_9 = True  #145 (line in Coconut source)
            if _coconut_match_check_9:  #145 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #145 (line in Coconut source)
                    func = _coconut_match_set_name_func  #145 (line in Coconut source)

            if _coconut_match_check_9:  #145 (line in Coconut source)

                    return _coconut_partial(either, _coconut_base_compose(func, (Left, 0, False)), Right)  #145 (line in Coconut source)



        if _coconut_match_check_9 is False:  #136 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def left[A, B, C]:', _coconut_match_args)  #136 (line in Coconut source)




_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #148 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def _mirror(e: Either[_coconut_typevar_A_7, _coconut_typevar_B_7]) -> Either[_coconut_typevar_B_7, _coconut_typevar_A_7]:  #148 (line in Coconut source)
    return _coconut_tail_call_of(either)(Right, Left, e)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mirror)  #148 (line in Coconut source)


if TYPE_CHECKING:  #151 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #151 (line in Coconut source)
    _coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #151 (line in Coconut source)
    _coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #151 (line in Coconut source)
    @_coconut.typing.overload  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def right(func: Kleisli[_coconut_typevar_A_8, _coconut_typevar_B_8]) -> Kleisli[Either[_coconut_typevar_C_7, _coconut_typevar_A_8], Either[_coconut_typevar_C_7, _coconut_typevar_B_8]]:  #151 (line in Coconut source)
        """
    right :: ArrowChoice a => a b c -> a (Either d b) (Either d c)
    """  #151 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #151 (line in Coconut source)
    @_coconut.typing.overload  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def right(func: SupportsAndThen) -> T.Any:  #151 (line in Coconut source)
        """
    right :: ArrowChoice a => a b c -> a (Either d b) (Either d c)
    """  #151 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #151 (line in Coconut source)
    @_coconut.typing.overload  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def right(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_8]) -> _coconut.typing.Callable[[Either[_coconut_typevar_C_7, _coconut_typevar_A_8]], Either[_coconut_typevar_C_7, _coconut_typevar_B_8]]:  #151 (line in Coconut source)
        """
    right :: ArrowChoice a => a b c -> a (Either d b) (Either d c)
    """  #151 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def right(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)
        """
    right :: ArrowChoice a => a b c -> a (Either d b) (Either d c)
    """  #151 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    @_coconut_match_params('0 func')  #154 (line in Coconut source)
    def right(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)
        """
    right :: ArrowChoice a => a b c -> a (Either d b) (Either d c)
    """  #151 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #151 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #151 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #151 (line in Coconut source)
        if TYPE_CHECKING:  #151 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #151 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #151 (line in Coconut source)
        if not _coconut_match_check_10:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                func = _coconut_sentinel  #158 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #158 (line in Coconut source)
                if (_is_arrow)(_coconut_match_temp_26):  #158 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_26  #158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                        _coconut_match_check_10 = True  #158 (line in Coconut source)
            if _coconut_match_check_10:  #158 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #158 (line in Coconut source)
                    func = _coconut_match_set_name_func  #158 (line in Coconut source)

            if _coconut_match_check_10:  #158 (line in Coconut source)

                    return _coconut_tail_call_of((andThen))((andThen)(_mirror, left(func)), _mirror)  #158 (line in Coconut source)

        if not _coconut_match_check_10:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #159 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #159 (line in Coconut source)
                func = _coconut_sentinel  #159 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #159 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_27  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_10 = True  #159 (line in Coconut source)
            if _coconut_match_check_10:  #159 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #159 (line in Coconut source)
                    func = _coconut_match_set_name_func  #159 (line in Coconut source)

            if _coconut_match_check_10:  #159 (line in Coconut source)

                    return _coconut_partial(either, Left, _coconut_base_compose(func, (Right, 0, False)))  #159 (line in Coconut source)



        if _coconut_match_check_10 is False:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def right[A, B, C]:', _coconut_match_args)  #151 (line in Coconut source)




if TYPE_CHECKING:  #162 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #162 (line in Coconut source)
    _coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #162 (line in Coconut source)
    _coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #162 (line in Coconut source)
    _coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #162 (line in Coconut source)
    @_coconut.typing.overload  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def choose(f: SupportsAndThen, g: T.Any) -> T.Any:  #162 (line in Coconut source)
        """
    (+++) :: ArrowChoice a => a b c -> a b' c' -> a (Either b b') (Either c c')
    """  #162 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #162 (line in Coconut source)
    @_coconut.typing.overload  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def choose(f: T.Any, g: SupportsAndThen) -> T.Any:  #162 (line in Coconut source)
        """
    (+++) :: ArrowChoice a => a b c -> a b' c' -> a (Either b b') (Either c c')
    """  #162 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #162 (line in Coconut source)
    @_coconut.typing.overload  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def choose(f: _coconut.typing.Callable[[_coconut_typevar_A_9], _coconut_typevar_B_9], g: _coconut.typing.Callable[[_coconut_typevar_C_8], _coconut_typevar_D_1]) -> _coconut.typing.Callable[[Either[_coconut_typevar_A_9, _coconut_typevar_C_8]], Either[_coconut_typevar_B_9, _coconut_typevar_D_1]]:  #162 (line in Coconut source)
        """
    (+++) :: ArrowChoice a => a b c -> a b' c' -> a (Either b b') (Either c c')
    """  #162 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def choose(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)
        """
    (+++) :: ArrowChoice a => a b c -> a b' c' -> a (Either b b') (Either c c')
    """  #162 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    @_coconut_match_params('0 f, g')  #165 (line in Coconut source)
    def choose(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)
        """
    (+++) :: ArrowChoice a => a b c -> a b' c' -> a (Either b b') (Either c c')
    """  #162 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #162 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #162 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #162 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #162 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #162 (line in Coconut source)
        if not _coconut_match_check_11:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #169 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                f = _coconut_sentinel  #169 (line in Coconut source)
                g = _coconut_sentinel  #169 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #169 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #169 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_28  #169 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_29  #169 (line in Coconut source)
                if not _coconut_match_kwargs:  #169 (line in Coconut source)
                    _coconut_match_check_11 = True  #169 (line in Coconut source)
            if _coconut_match_check_11:  #169 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #169 (line in Coconut source)
                    f = _coconut_match_set_name_f  #169 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #169 (line in Coconut source)
                    g = _coconut_match_set_name_g  #169 (line in Coconut source)
            if _coconut_match_check_11 and not (_is_arrow(f) or _is_arrow(g)):  #169 (line in Coconut source)
                _coconut_match_check_11 = False  #169 (line in Coconut source)

            if _coconut_match_check_11:  #169 (line in Coconut source)

                    if TYPE_CHECKING:  #169 (line in Coconut source)
                        assert _is_arrow(f) or _is_arrow(g)  #169 (line in Coconut source)
                    return _coconut_tail_call_of((andThen))(left(liftArrow(f, g)), right(liftArrow(g, f)))  #169 (line in Coconut source)

        if not _coconut_match_check_11:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #170 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #170 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #170 (line in Coconut source)
                f = _coconut_sentinel  #170 (line in Coconut source)
                g = _coconut_sentinel  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #170 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #170 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_30  #170 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_31  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_11 = True  #170 (line in Coconut source)
            if _coconut_match_check_11:  #170 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #170 (line in Coconut source)
                    f = _coconut_match_set_name_f  #170 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #170 (line in Coconut source)
                    g = _coconut_match_set_name_g  #170 (line in Coconut source)

            if _coconut_match_check_11:  #170 (line in Coconut source)

                    return _coconut_partial(either, _coconut_base_compose(f, (Left, 0, False)), _coconut_base_compose(g, (Right, 0, False)))  #170 (line in Coconut source)



        if _coconut_match_check_11 is False:  #162 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def choose[A, B, C, D]:', _coconut_match_args)  #162 (line in Coconut source)




if TYPE_CHECKING:  #173 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #173 (line in Coconut source)
    _coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #173 (line in Coconut source)
    _coconut_typevar_C_9 = _coconut.typing.TypeVar("_coconut_typevar_C_9", infer_variance=True)  #173 (line in Coconut source)
    @_coconut.typing.overload  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def fanin(f: SupportsAndThen, g: T.Any) -> T.Any:  #173 (line in Coconut source)
        """
    (|||) :: ArrowChoice a => a b d -> a c d -> a (Either b c) d
    """  #173 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #173 (line in Coconut source)
    @_coconut.typing.overload  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def fanin(f: T.Any, g: SupportsAndThen) -> T.Any:  #173 (line in Coconut source)
        """
    (|||) :: ArrowChoice a => a b d -> a c d -> a (Either b c) d
    """  #173 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #173 (line in Coconut source)
    @_coconut.typing.overload  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def fanin(f: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_C_9], g: _coconut.typing.Callable[[_coconut_typevar_B_10], _coconut_typevar_C_9]) -> _coconut.typing.Callable[[Either[_coconut_typevar_A_10, _coconut_typevar_B_10]], _coconut_typevar_C_9]:  #173 (line in Coconut source)
        """
    (|||) :: ArrowChoice a => a b d -> a c d -> a (Either b c) d
    """  #173 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def fanin(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)
        """
    (|||) :: ArrowChoice a => a b d -> a c d -> a (Either b c) d
    """  #173 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #173 (line in Coconut source)
else:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    @_coconut_match_params('0 f, g')  #176 (line in Coconut source)
    def fanin(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)
        """
    (|||) :: ArrowChoice a => a b d -> a c d -> a (Either b c) d
    """  #173 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #173 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #173 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #173 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #173 (line in Coconut source)
        if TYPE_CHECKING:  #173 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #173 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #173 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #173 (line in Coconut source)
        if not _coconut_match_check_12:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #180 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                f = _coconut_sentinel  #180 (line in Coconut source)
                g = _coconut_sentinel  #180 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #180 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #180 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_32  #180 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_33  #180 (line in Coconut source)
                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                    _coconut_match_check_12 = True  #180 (line in Coconut source)
            if _coconut_match_check_12:  #180 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #180 (line in Coconut source)
                    f = _coconut_match_set_name_f  #180 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #180 (line in Coconut source)
                    g = _coconut_match_set_name_g  #180 (line in Coconut source)
            if _coconut_match_check_12 and not (_is_arrow(f) or _is_arrow(g)):  #180 (line in Coconut source)
                _coconut_match_check_12 = False  #180 (line in Coconut source)

            if _coconut_match_check_12:  #180 (line in Coconut source)

                    if TYPE_CHECKING:  #180 (line in Coconut source)
                        assert _is_arrow(f) or _is_arrow(g)  #180 (line in Coconut source)
                    return _coconut_tail_call_of((andThen))(choose(f, g), _coconut_partial(either, ident, ident))  #180 (line in Coconut source)

        if not _coconut_match_check_12:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #181 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #181 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #181 (line in Coconut source)
            if TYPE_CHECKING:  #181 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #181 (line in Coconut source)
                f = _coconut_sentinel  #181 (line in Coconut source)
                g = _coconut_sentinel  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #181 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #181 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_34  #181 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_35  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_12 = True  #181 (line in Coconut source)
            if _coconut_match_check_12:  #181 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #181 (line in Coconut source)
                    f = _coconut_match_set_name_f  #181 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #181 (line in Coconut source)
                    g = _coconut_match_set_name_g  #181 (line in Coconut source)

            if _coconut_match_check_12:  #181 (line in Coconut source)

                    return _coconut_partial(either, f, g)  #181 (line in Coconut source)


# ArrowApply:



        if _coconut_match_check_12 is False:  #173 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fanin[A, B, C]:', _coconut_match_args)  #173 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #187 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #187 (line in Coconut source)

def app(pair: (_coconut.typing.Tuple[_coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_11], _coconut_typevar_A_11])) -> _coconut_typevar_B_11:  #187 (line in Coconut source)
    """
    app :: ArrowApply a => a (a b c, b) c
    -- as a function, it applies a function to an argument; used with
    --  Kleisli arrows, it applies one of those
    """  #192 (line in Coconut source)
    _coconut_where_f_0, _coconut_where_x_0 = pair  #194 (line in Coconut source)


    return _coconut_where_f_0(_coconut_where_x_0)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(app)  #187 (line in Coconut source)


_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #197 (line in Coconut source)
_coconut_typevar_C_10 = _coconut.typing.TypeVar("_coconut_typevar_C_10", infer_variance=True)  #203 (line in Coconut source)
_coconut_typevar_C_11 = _coconut.typing.TypeVar("_coconut_typevar_C_11", infer_variance=True)  #205 (line in Coconut source)
_coconut_typevar_C_12 = _coconut.typing.TypeVar("_coconut_typevar_C_12", infer_variance=True)  #207 (line in Coconut source)
_coconut_typevar_C_13 = _coconut.typing.TypeVar("_coconut_typevar_C_13", infer_variance=True)  #213 (line in Coconut source)
if TYPE_CHECKING:  #197 (line in Coconut source)
    class _coconut_data_fields_ArrowMonad(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_12]):  #197 (line in Coconut source)
        __match_args__ = ('runArrowMonad',)  #197 (line in Coconut source)
        def __new__(cls, runArrowMonad: 'T.Any') -> 'ArrowMonad[_coconut.typing.Any]':  #197 (line in Coconut source)
            raise _coconut.NotImplementedError()  #197 (line in Coconut source)
        @_coconut.property  #197 (line in Coconut source)
        def runArrowMonad(self) -> 'T.Any':  #197 (line in Coconut source)
            raise _coconut.NotImplementedError()  #197 (line in Coconut source)
else:  #197 (line in Coconut source)
    class _coconut_data_fields_ArrowMonad(_coconut.typing.NamedTuple("ArrowMonad", [("runArrowMonad", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_B_12]):  #197 (line in Coconut source)
        __slots__ = ()  #197 (line in Coconut source)
class ArrowMonad(_coconut_data_fields_ArrowMonad[_coconut_typevar_B_12], Monadic[_coconut_typevar_B_12], _coconut.typing.Generic[_coconut_typevar_B_12]):  #197 (line in Coconut source)
    """
    newtype ArrowMonad a b = ArrowMonad (a () b)
    -- the Monad that any ArrowApply gives
    """  #201 (line in Coconut source)
    __slots__ = ()  #197 (line in Coconut source)
    _coconut_is_data = True  #197 (line in Coconut source)
    __match_args__ = ('runArrowMonad',)  #197 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #197 (line in Coconut source)
    def __eq__(self, other):  #197 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #197 (line in Coconut source)
    def __hash__(self):  #197 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #197 (line in Coconut source)
    if not TYPE_CHECKING:  #197 (line in Coconut source)
        runArrowMonad: T.Any  #197 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #197 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #197 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #197 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #197 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #197 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runArrowMonad,) = _coconut.data_field_getters(1)  #197 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #197 (line in Coconut source)

    @staticmethod  #202 (line in Coconut source)
    def __pure__(x: _coconut_typevar_C_10) -> ArrowMonad[_coconut_typevar_C_10]:  #203 (line in Coconut source)
        return ArrowMonad(const(x))  #203 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_12], _coconut_typevar_C_11]) -> ArrowMonad[_coconut_typevar_C_11]:  #205 (line in Coconut source)
        return ArrowMonad((andThen)(self.runArrowMonad, func))  #205 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_12], ArrowMonad[_coconut_typevar_C_12]]) -> ArrowMonad[_coconut_typevar_C_12]:  #207 (line in Coconut source)
        return ArrowMonad((andThen)((andThen)(self.runArrowMonad, (lambda x: (_unit_arrow(func(x), self), ()))), app))  #208 (line in Coconut source)


    @staticmethod  #210 (line in Coconut source)
    def __empty__() -> ArrowMonad[T.Any]:  #211 (line in Coconut source)
        return ArrowMonad(empty)  #211 (line in Coconut source)


    def __alt__(self, other: ArrowMonad[_coconut_typevar_C_13]) -> ArrowMonad[_coconut.typing.Union[_coconut_typevar_B_12, _coconut_typevar_C_13]]:  #213 (line in Coconut source)
        return ArrowMonad((alt)(self.runArrowMonad, other.runArrowMonad))  #214 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runArrowMonad',))  #214 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def _unit_arrow(m: ArrowMonad, example: ArrowMonad) -> T.Any:  #217 (line in Coconut source)
    return _coconut_tail_call_of(liftArrow)(m.runArrowMonad, example.runArrowMonad)  #218 (line in Coconut source)


# ArrowZero and ArrowPlus:


#: zeroArrow :: ArrowZero a => a b c
#: -- a placeholder that acts like any ArrowZero, as empty does for
#: --  Alternatives
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unit_arrow)  #217 (line in Coconut source)


zeroArrow: T.Any = empty  #227 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #227 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def plusArrow(f: T.Any, g: T.Any) -> T.Any:  #230 (line in Coconut source)
    """
    (<+>) :: ArrowPlus a => a b c -> a b c -> a b c
    -- (<+> is Prettyprinter's operator here)
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of((alt))(liftArrow(f, g), liftArrow(g, f))  #235 (line in Coconut source)


# ArrowLoop:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plusArrow)  #230 (line in Coconut source)


if TYPE_CHECKING:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    def loop(func: T.Any) -> T.Any:  #241 (line in Coconut source)
        """
    loop :: ArrowLoop a => a (b, d) (c, d) -> a b c
    -- feeds an arrow's second output back in as its second input. Python is
    --  strict, so (as with fix and mfix) the arrow gets a thunk for that
    --  input, which it can only call once the arrow has returned; e.g.
    --      loop(def ((n, rec)) => (() => fac(n), fac) where:
    --          fac = (k => k * rec()(k - 1) if k > 0 else 1))
    --  is a function that returns a thunk for n!
    """  #241 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #241 (line in Coconut source)
else:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    @_coconut_match_params('0 func', {"func": 'T.Any', "return": 'T.Any'})  #250 (line in Coconut source)
    def loop(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)
        """
    loop :: ArrowLoop a => a (b, d) (c, d) -> a b c
    -- feeds an arrow's second output back in as its second input. Python is
    --  strict, so (as with fix and mfix) the arrow gets a thunk for that
    --  input, which it can only call once the arrow has returned; e.g.
    --      loop(def ((n, rec)) => (() => fac(n), fac) where:
    --          fac = (k => k * rec()(k - 1) if k > 0 else 1))
    --  is a function that returns a thunk for n!
    """  #241 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #241 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #241 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #241 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #241 (line in Coconut source)
        if TYPE_CHECKING:  #241 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #241 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #241 (line in Coconut source)
        if not _coconut_match_check_13:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #252 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                func = _coconut_sentinel  #252 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #252 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_36  #252 (line in Coconut source)
                if not _coconut_match_kwargs:  #252 (line in Coconut source)
                    _coconut_match_check_13 = True  #252 (line in Coconut source)
            if _coconut_match_check_13:  #252 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #252 (line in Coconut source)
                    func = _coconut_match_set_name_func  #252 (line in Coconut source)
            if _coconut_match_check_13 and not ((defines)(func, "__loop__")):  #252 (line in Coconut source)
                _coconut_match_check_13 = False  #252 (line in Coconut source)

            if _coconut_match_check_13:  #252 (line in Coconut source)

                    if TYPE_CHECKING:  #252 (line in Coconut source)
                        assert (defines)(func, "__loop__")  #252 (line in Coconut source)
                    return _coconut_tail_call_of(method(func, "__loop__"))()  #252 (line in Coconut source)

        if not _coconut_match_check_13:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #253 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #253 (line in Coconut source)
            if TYPE_CHECKING:  #253 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #253 (line in Coconut source)
                func = _coconut_sentinel  #253 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #253 (line in Coconut source)
                if (_is_arrow)(_coconut_match_temp_37):  #253 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_37  #253 (line in Coconut source)
                    if not _coconut_match_kwargs:  #253 (line in Coconut source)
                        _coconut_match_check_13 = True  #253 (line in Coconut source)
            if _coconut_match_check_13:  #253 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #253 (line in Coconut source)
                    func = _coconut_match_set_name_func  #253 (line in Coconut source)

            if _coconut_match_check_13:  #253 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("ArrowLoop", func)  #253 (line in Coconut source)

        if not _coconut_match_check_13:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #254 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #254 (line in Coconut source)
            if TYPE_CHECKING:  #254 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #254 (line in Coconut source)
                func = _coconut_sentinel  #254 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #254 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_38  #254 (line in Coconut source)
                if not _coconut_match_kwargs:  #254 (line in Coconut source)
                    _coconut_match_check_13 = True  #254 (line in Coconut source)
            if _coconut_match_check_13:  #254 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #254 (line in Coconut source)
                    func = _coconut_match_set_name_func  #254 (line in Coconut source)

            if _coconut_match_check_13:  #254 (line in Coconut source)

                    def looped(x: T.Any) -> T.Any:  #255 (line in Coconut source)
                        knot = _Knot()  #256 (line in Coconut source)
                        y, fed_back = func((x, knot))  #257 (line in Coconut source)
                        knot.tie(fed_back)  #258 (line in Coconut source)
                        return y  #259 (line in Coconut source)

                    if not TYPE_CHECKING: _coconut_lazy_annotate_def(looped, None, {"T": lambda: T})  #255 (line in Coconut source)


                    return looped  #261 (line in Coconut source)




        if _coconut_match_check_13 is False:  #241 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def loop:', _coconut_match_args)  #241 (line in Coconut source)




runKleisli = ((lambda _coconut_obj: _coconut_obj.runKleisli) if TYPE_CHECKING else _coconut.operator.attrgetter("runKleisli"))  #273 (line in Coconut source)

_coconut_op_U2a_U2a_U2a = split  #275 (line in Coconut source)
_coconut_op_U26_U26_U26 = fanout  #276 (line in Coconut source)
_coconut_op_U2b_U2b_U2b = choose  #277 (line in Coconut source)
_coconut_op_U7c_U7c_U7c = fanin  #278 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def preArrow(f: _coconut.typing.Callable[[T.Any], T.Any], arrow: T.Any) -> T.Any:  #281 (line in Coconut source)
    """
    (^>>) :: Arrow a => (b -> c) -> a c d -> a b d
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(andThen)(liftArrow(f, arrow), arrow)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preArrow)  #281 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def postArrow(arrow: T.Any, f: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #288 (line in Coconut source)
    """
    (>>^) :: Arrow a => a b c -> (c -> d) -> a b d
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(andThen)(arrow, liftArrow(f, arrow))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postArrow)  #288 (line in Coconut source)


_coconut_op_U5e_U3e_U3e = preArrow  #295 (line in Coconut source)
_coconut_op_U3e_U3e_U5e = postArrow  #296 (line in Coconut source)
_coconut_op_U5e_U3c_U3c = lambda f, arrow: postArrow(arrow, f)  #297 (line in Coconut source)
_coconut_op_U3c_U3c_U5e = lambda arrow, f: preArrow(f, arrow)  #298 (line in Coconut source)


__all__ = ["runKleisli", "Kleisli", "andThen", "dot", "arr", "first", "second", "split", "fanout", "returnA", "left", "right", "choose", "fanin", "app", "ArrowMonad", "zeroArrow", "plusArrow", "loop", "_coconut_op_U2a_U2a_U2a", "_coconut_op_U26_U26_U26", "_coconut_op_U2b_U2b_U2b", "_coconut_op_U7c_U7c_U7c", "preArrow", "postArrow", "_coconut_op_U5e_U3e_U3e", "_coconut_op_U3e_U3e_U5e", "_coconut_op_U5e_U3c_U3c", "_coconut_op_U3c_U3c_U5e"]  #301 (line in Coconut source)
