#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf5f2fbb1

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Control/Arrow/__init__.coco by the Coconut compiler; edit that file rather than this one.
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #24 (line in Coconut source)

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
from prelude.Control.Category import andThen  #29 (line in Coconut source)
from prelude.Control.Category import dot  #29 (line in Coconut source)
from prelude.Control.Category import liftArrow  #29 (line in Coconut source)
from prelude.Control.Category import SupportsAndThen  #29 (line in Coconut source)
from prelude.Control.Category import _is_arrow  #29 (line in Coconut source)
from prelude.Control.Monad.Fix import mfix  #30 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #77 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_Kleisli(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #33 (line in Coconut source)
        __match_args__ = ('runKleisli',)  #33 (line in Coconut source)
        def __new__(cls, runKleisli: '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]') -> 'Kleisli[_coconut_typevar_A_0, _coconut.typing.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def runKleisli(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_Kleisli(_coconut.NamedTuple("Kleisli", [("runKleisli", '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #33 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        runKleisli: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runKleisli,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

    if TYPE_CHECKING:  #40 (line in Coconut source)
        @staticmethod  #40 (line in Coconut source)
        @_coconut_tco  #40 (line in Coconut source)
        def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Kleisli[T.Any, T.Any]:  #40 (line in Coconut source)

            if func is app:  #44 (line in Coconut source)
                return Kleisli.__app__()  #44 (line in Coconut source)
            return Kleisli(_coconut_base_compose(func, (pure, 0, False)))  #45 (line in Coconut source)

    else:  #40 (line in Coconut source)
        @staticmethod  #40 (line in Coconut source)
        @_coconut_tco  #41 (line in Coconut source)
        @_coconut_match_params('0 func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'Kleisli[T.Any, T.Any]'}, classdict=_coconut.locals())  #41 (line in Coconut source)
        def __arr__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #41 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #41 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #41 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #41 (line in Coconut source)
            # (lifting app gives the app of Kleisli arrows)
            if not _coconut_match_check_0:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #44 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_0  #44 (line in Coconut source)
                    if not _coconut_match_kwargs:  #44 (line in Coconut source)
                        _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    func = _coconut_match_set_name_func  #44 (line in Coconut source)
                    if func is app:  #44 (line in Coconut source)

                        return _coconut_tail_call_of(Kleisli.__app__)()  #44 (line in Coconut source)
                    else:  #44 (line in Coconut source)
                        _coconut_match_check_0 = False  #44 (line in Coconut source)

            if not _coconut_match_check_0:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #45 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #45 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_1  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    func = _coconut_match_set_name_func  #45 (line in Coconut source)

                    return Kleisli(_coconut_base_compose(func, (pure, 0, False)))  #45 (line in Coconut source)


            if _coconut_match_check_0 is False:  #41 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __arr__', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)




    def __andThen__(self, other: Kleisli[_coconut_typevar_B_0, _coconut_typevar_C_0]) -> Kleisli[_coconut_typevar_A_0, _coconut_typevar_C_0]:  #47 (line in Coconut source)
        return Kleisli(kleisli(self.runKleisli, other.runKleisli))  #48 (line in Coconut source)


    def __first__(self) -> Kleisli[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any]), (_coconut.typing.Tuple[_coconut_typevar_B_0, T.Any])]:  #50 (line in Coconut source)
        if TYPE_CHECKING:  #51 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda y: (y, z), self.runKleisli(x))) for [x, z] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #51 (line in Coconut source)
        else:  #51 (line in Coconut source)
            @_coconut_tco  #51 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #51 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
                if TYPE_CHECKING:  #51 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #51 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut.unmatched  #51 (line in Coconut source)
                    x = _coconut.unmatched  #51 (line in Coconut source)
                    z = _coconut.unmatched  #51 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #51 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #51 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #51 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #51 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #51 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #51 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_2[1]  #51 (line in Coconut source)
                if _coconut_match_kwargs:  #51 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)
                x = _coconut_match_set_name_x  #51 (line in Coconut source)
                z = _coconut_match_set_name_z  #51 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #51 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, z))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(lambda y: (y, z), self.runKleisli(x))  #51 (line in Coconut source)

        return Kleisli(((lambda _coconut_lambda_arg_0: ([(fmap(lambda y: (y, z), self.runKleisli(x))) for [x, z] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #51 (line in Coconut source)


    def __left__(self) -> Kleisli[Either[_coconut_typevar_A_0, T.Any], Either[_coconut_typevar_B_0, T.Any]]:  #53 (line in Coconut source)
        return Kleisli(_coconut_lambda_partial(either, lambda x: fmap(Left, self.runKleisli(x)), _coconut_base_compose(Right, (pure, 0, False))))  #54 (line in Coconut source)


    def __loop__(self) -> Kleisli[T.Any, T.Any]:  #56 (line in Coconut source)
        _coconut_where_run_0: T.Any = self.runKleisli  #62 (line in Coconut source)

        # (for Data.Profunctor's wander)
        return Kleisli(  #57 (line in Coconut source)
            lambda x: fmap(  #58 (line in Coconut source)
                _coconut.operator.itemgetter((0)), mfix(lambda result: _coconut_where_run_0((x, lambda: result()[1])))))  #59 (line in Coconut source)


    def __wander__(  #65 (line in Coconut source)
        self,  #66 (line in Coconut source)
        trav: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut.typing.Callable[[T.Any], T.Any]]  #67 (line in Coconut source)
        ) -> Kleisli[T.Any, T.Any]:  #68 (line in Coconut source)
        return Kleisli(trav(self.runKleisli))  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    def __app__() -> Kleisli[T.Any, T.Any]:  #72 (line in Coconut source)
        if TYPE_CHECKING:  #72 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(f.runKleisli(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #72 (line in Coconut source)
        else:  #72 (line in Coconut source)
            @_coconut_tco  #72 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #72 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
                if TYPE_CHECKING:  #72 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut.unmatched  #72 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #72 (line in Coconut source)
                    f = _coconut.unmatched  #72 (line in Coconut source)
                    x = _coconut.unmatched  #72 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #72 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #72 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #72 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #72 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #72 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_3[0]  #72 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3[1]  #72 (line in Coconut source)
                if _coconut_match_kwargs:  #72 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
                f = _coconut_match_set_name_f  #72 (line in Coconut source)
                x = _coconut_match_set_name_x  #72 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #72 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((f, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #72 (line in Coconut source)
                return _coconut_tail_call_of(f.runKleisli)(x)  #72 (line in Coconut source)

        return Kleisli(((lambda _coconut_lambda_arg_0: ([(f.runKleisli(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    def __empty__() -> Kleisli[T.Any, T.Any]:  #75 (line in Coconut source)
        return Kleisli(const(empty))  #75 (line in Coconut source)


    def __alt__(self, other: Kleisli[_coconut_typevar_A_0, _coconut_typevar_C_1]) -> Kleisli[_coconut_typevar_A_0, _coconut.Union[_coconut_typevar_B_0, _coconut_typevar_C_1]]:  #77 (line in Coconut source)
        return Kleisli(lambda x: (alt)(self.runKleisli(x), other.runKleisli(x)))  #78 (line in Coconut source)


    # Arrow:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runKleisli',))  #78 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #84 (line in Coconut source)

def arr(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]:  #84 (line in Coconut source)
    """
    arr :: Arrow a => (b -> c) -> a b c
    -- the identity, since a function is an arrow, and is lifted into any
    --  other arrow that it's used with
    """  #89 (line in Coconut source)
    return func  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arr)  #84 (line in Coconut source)


if TYPE_CHECKING:  #93 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #93 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #93 (line in Coconut source)
    _coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #93 (line in Coconut source)
    @_coconut.typing.overload  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def first(func: Kleisli[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> Kleisli[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_C_2]), (_coconut.typing.Tuple[_coconut_typevar_B_2, _coconut_typevar_C_2])]:  #93 (line in Coconut source)
        """
    first :: Arrow a => a b c -> a (b, d) (c, d)
    """  #93 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #93 (line in Coconut source)
    @_coconut.typing.overload  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def first(func: SupportsAndThen) -> T.Any:  #93 (line in Coconut source)
        """
    first :: Arrow a => a b c -> a (b, d) (c, d)
    """  #93 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #93 (line in Coconut source)
    @_coconut.typing.overload  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def first(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_2]) -> _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_C_2])], (_coconut.typing.Tuple[_coconut_typevar_B_2, _coconut_typevar_C_2])]:  #93 (line in Coconut source)
        """
    first :: Arrow a => a b c -> a (b, d) (c, d)
    """  #93 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def first(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """
    first :: Arrow a => a b c -> a (b, d) (c, d)
    """  #93 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    @_coconut_match_params('0 func')  #93 (line in Coconut source)
    def first(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """
    first :: Arrow a => a b c -> a (b, d) (c, d)
    """  #93 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #93 (line in Coconut source)
        if not _coconut_match_check_1:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #100 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_4  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_1 = True  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                func = _coconut_match_set_name_func  #100 (line in Coconut source)
                if (defines)(func, "__first__"):  #100 (line in Coconut source)

                    return _coconut_tail_call_of(method(func, "__first__"))()  #100 (line in Coconut source)
                else:  #100 (line in Coconut source)
                    _coconut_match_check_1 = False  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #101 (line in Coconut source)
                if (_is_arrow)(_coconut_match_temp_5):  #101 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_5  #101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                        _coconut_match_check_1 = True  #101 (line in Coconut source)
            if _coconut_match_check_1:  #101 (line in Coconut source)
                func = _coconut_match_set_name_func  #101 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Arrow", func)  #101 (line in Coconut source)

        if not _coconut_match_check_1:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #102 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_1 = True  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                func = _coconut_match_set_name_func  #102 (line in Coconut source)

                @_coconut_match_params('1 _coconut_match_arg_0')  #102 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
                    if TYPE_CHECKING:  #102 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut.unmatched  #102 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut.unmatched  #102 (line in Coconut source)
                        x = _coconut.unmatched  #102 (line in Coconut source)
                        y = _coconut.unmatched  #102 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #102 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #102 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #102 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7[0]  #102 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_7[1]  #102 (line in Coconut source)
                    if _coconut_match_kwargs:  #102 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
                    x = _coconut_match_set_name_x  #102 (line in Coconut source)
                    y = _coconut_match_set_name_y  #102 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #102 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #102 (line in Coconut source)
                    return (func(x), y)  #102 (line in Coconut source)

                return _coconut_lambda_2  #102 (line in Coconut source)



        if _coconut_match_check_1 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def first[A, B, C]', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




if TYPE_CHECKING:  #105 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #105 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #105 (line in Coconut source)
    _coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #105 (line in Coconut source)
    @_coconut.typing.overload  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def second(func: Kleisli[_coconut_typevar_A_3, _coconut_typevar_B_3]) -> Kleisli[(_coconut.typing.Tuple[_coconut_typevar_C_3, _coconut_typevar_A_3]), (_coconut.typing.Tuple[_coconut_typevar_C_3, _coconut_typevar_B_3])]:  #105 (line in Coconut source)
        """
    second :: Arrow a => a b c -> a (d, b) (d, c)
    """  #105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #105 (line in Coconut source)
    @_coconut.typing.overload  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def second(func: SupportsAndThen) -> T.Any:  #105 (line in Coconut source)
        """
    second :: Arrow a => a b c -> a (d, b) (d, c)
    """  #105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #105 (line in Coconut source)
    @_coconut.typing.overload  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def second(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_3]) -> _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_C_3, _coconut_typevar_A_3])], (_coconut.typing.Tuple[_coconut_typevar_C_3, _coconut_typevar_B_3])]:  #105 (line in Coconut source)
        """
    second :: Arrow a => a b c -> a (d, b) (d, c)
    """  #105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def second(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """
    second :: Arrow a => a b c -> a (d, b) (d, c)
    """  #105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('0 func')  #105 (line in Coconut source)
    def second(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """
    second :: Arrow a => a b c -> a (d, b) (d, c)
    """  #105 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #105 (line in Coconut source)
        if not _coconut_match_check_2:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #112 (line in Coconut source)
                if (_is_arrow)(_coconut_match_temp_8):  #112 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_8  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_2 = True  #112 (line in Coconut source)
            if _coconut_match_check_2:  #112 (line in Coconut source)
                func = _coconut_match_set_name_func  #112 (line in Coconut source)

                return _coconut_tail_call_of((andThen))((andThen)(swap, first(func)), swap)  #112 (line in Coconut source)

        if not _coconut_match_check_2:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #113 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_9  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_2 = True  #113 (line in Coconut source)
            if _coconut_match_check_2:  #113 (line in Coconut source)
                func = _coconut_match_set_name_func  #113 (line in Coconut source)

                @_coconut_match_params('1 _coconut_match_arg_0')  #113 (line in Coconut source)
                def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
                    if TYPE_CHECKING:  #113 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut.unmatched  #113 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut.unmatched  #113 (line in Coconut source)
                        x = _coconut.unmatched  #113 (line in Coconut source)
                        y = _coconut.unmatched  #113 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #113 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #113 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #113 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10[0]  #113 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_10[1]  #113 (line in Coconut source)
                    if _coconut_match_kwargs:  #113 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)
                    x = _coconut_match_set_name_x  #113 (line in Coconut source)
                    y = _coconut_match_set_name_y  #113 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #113 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)
                    return (x, func(y))  #113 (line in Coconut source)

                return _coconut_lambda_3  #113 (line in Coconut source)



        if _coconut_match_check_2 is False:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def second[A, B, C]', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




if TYPE_CHECKING:  #116 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #116 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #116 (line in Coconut source)
    _coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #116 (line in Coconut source)
    _coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #116 (line in Coconut source)
    @_coconut.typing.overload  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def split(f: SupportsAndThen, g: T.Any) -> T.Any:  #116 (line in Coconut source)
        """
    (***) :: Arrow a => a b c -> a b' c' -> a (b, b') (c, c')
    -- for functions, Coconut's lift_apart((,))(f, g), applied to a pair
    """  #116 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #116 (line in Coconut source)
    @_coconut.typing.overload  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def split(f: T.Any, g: SupportsAndThen) -> T.Any:  #116 (line in Coconut source)
        """
    (***) :: Arrow a => a b c -> a b' c' -> a (b, b') (c, c')
    -- for functions, Coconut's lift_apart((,))(f, g), applied to a pair
    """  #116 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #116 (line in Coconut source)
    @_coconut.typing.overload  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def split(f: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_4], g: _coconut.typing.Callable[[_coconut_typevar_C_4], _coconut_typevar_D_0]) -> _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_C_4])], (_coconut.typing.Tuple[_coconut_typevar_B_4, _coconut_typevar_D_0])]:  #116 (line in Coconut source)
        """
    (***) :: Arrow a => a b c -> a b' c' -> a (b, b') (c, c')
    -- for functions, Coconut's lift_apart((,))(f, g), applied to a pair
    """  #116 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def split(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
        """
    (***) :: Arrow a => a b c -> a b' c' -> a (b, b') (c, c')
    -- for functions, Coconut's lift_apart((,))(f, g), applied to a pair
    """  #116 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    @_coconut_match_params('0 f, g')  #116 (line in Coconut source)
    def split(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
        """
    (***) :: Arrow a => a b c -> a b' c' -> a (b, b') (c, c')
    -- for functions, Coconut's lift_apart((,))(f, g), applied to a pair
    """  #116 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #116 (line in Coconut source)
        if not _coconut_match_check_3:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #124 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #124 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_11  #124 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_12  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_3 = True  #124 (line in Coconut source)
            if _coconut_match_check_3:  #124 (line in Coconut source)
                f = _coconut_match_set_name_f  #124 (line in Coconut source)
                g = _coconut_match_set_name_g  #124 (line in Coconut source)
                if _is_arrow(f) or _is_arrow(g):  #124 (line in Coconut source)

                    return _coconut_tail_call_of((andThen))(first(liftArrow(f, g)), second(  #124 (line in Coconut source)
                        liftArrow(g, f)))  #125 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut_match_check_3 = False  #124 (line in Coconut source)

        if not _coconut_match_check_3:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #127 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #127 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_13  #127 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_14  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_3 = True  #127 (line in Coconut source)
            if _coconut_match_check_3:  #127 (line in Coconut source)
                f = _coconut_match_set_name_f  #127 (line in Coconut source)
                g = _coconut_match_set_name_g  #127 (line in Coconut source)

                return lambda pair: (lift_apart((_coconut_comma_op), f, g))(*pair)  #127 (line in Coconut source)



        if _coconut_match_check_3 is False:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def split[A, B, C, D]', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)




if TYPE_CHECKING:  #130 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #130 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #130 (line in Coconut source)
    _coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #130 (line in Coconut source)
    @_coconut.typing.overload  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def fanout(f: SupportsAndThen, g: T.Any) -> T.Any:  #130 (line in Coconut source)
        """
    (&&&) :: Arrow a => a b c -> a b c' -> a b (c, c')
    -- for functions, Coconut's lift((,))(f, g)
    """  #130 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #130 (line in Coconut source)
    @_coconut.typing.overload  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def fanout(f: T.Any, g: SupportsAndThen) -> T.Any:  #130 (line in Coconut source)
        """
    (&&&) :: Arrow a => a b c -> a b c' -> a b (c, c')
    -- for functions, Coconut's lift((,))(f, g)
    """  #130 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #130 (line in Coconut source)
    @_coconut.typing.overload  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def fanout(f: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_B_5], g: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_C_5]) -> _coconut.typing.Callable[[_coconut_typevar_A_5], (_coconut.typing.Tuple[_coconut_typevar_B_5, _coconut_typevar_C_5])]:  #130 (line in Coconut source)
        """
    (&&&) :: Arrow a => a b c -> a b c' -> a b (c, c')
    -- for functions, Coconut's lift((,))(f, g)
    """  #130 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def fanout(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)
        """
    (&&&) :: Arrow a => a b c -> a b c' -> a b (c, c')
    -- for functions, Coconut's lift((,))(f, g)
    """  #130 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    @_coconut_match_params('0 f, g')  #130 (line in Coconut source)
    def fanout(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)
        """
    (&&&) :: Arrow a => a b c -> a b c' -> a b (c, c')
    -- for functions, Coconut's lift((,))(f, g)
    """  #130 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #130 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #130 (line in Coconut source)
        if not _coconut_match_check_4:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #138 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #138 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_15  #138 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_16  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_4 = True  #138 (line in Coconut source)
            if _coconut_match_check_4:  #138 (line in Coconut source)
                f = _coconut_match_set_name_f  #138 (line in Coconut source)
                g = _coconut_match_set_name_g  #138 (line in Coconut source)
                if _is_arrow(f) or _is_arrow(g):  #138 (line in Coconut source)

                    return _coconut_tail_call_of((andThen))((lambda x: (x, x)), split(f, g))  #138 (line in Coconut source)
                else:  #138 (line in Coconut source)
                    _coconut_match_check_4 = False  #138 (line in Coconut source)

        if not _coconut_match_check_4:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #139 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #139 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_17  #139 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_18  #139 (line in Coconut source)
                if not _coconut_match_kwargs:  #139 (line in Coconut source)
                    _coconut_match_check_4 = True  #139 (line in Coconut source)
            if _coconut_match_check_4:  #139 (line in Coconut source)
                f = _coconut_match_set_name_f  #139 (line in Coconut source)
                g = _coconut_match_set_name_g  #139 (line in Coconut source)

                return lift((_coconut_comma_op), f, g)  #139 (line in Coconut source)


        #: returnA :: Arrow a => a b b

        if _coconut_match_check_4 is False:  #130 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fanout[A, B, C]', _coconut_match_args, _coconut_match_kwargs)  #130 (line in Coconut source)




returnA = ident  #143 (line in Coconut source)


# ArrowChoice:


if TYPE_CHECKING:  #149 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #149 (line in Coconut source)
    _coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #149 (line in Coconut source)
    _coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #149 (line in Coconut source)
    @_coconut.typing.overload  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def left(func: Kleisli[_coconut_typevar_A_6, _coconut_typevar_B_6]) -> Kleisli[Either[_coconut_typevar_A_6, _coconut_typevar_C_6], Either[_coconut_typevar_B_6, _coconut_typevar_C_6]]:  #149 (line in Coconut source)
        """
    left :: ArrowChoice a => a b c -> a (Either b d) (Either c d)
    """  #149 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #149 (line in Coconut source)
    @_coconut.typing.overload  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def left(func: SupportsAndThen) -> T.Any:  #149 (line in Coconut source)
        """
    left :: ArrowChoice a => a b c -> a (Either b d) (Either c d)
    """  #149 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #149 (line in Coconut source)
    @_coconut.typing.overload  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def left(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_6]) -> _coconut.typing.Callable[[Either[_coconut_typevar_A_6, _coconut_typevar_C_6]], Either[_coconut_typevar_B_6, _coconut_typevar_C_6]]:  #149 (line in Coconut source)
        """
    left :: ArrowChoice a => a b c -> a (Either b d) (Either c d)
    """  #149 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def left(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
        """
    left :: ArrowChoice a => a b c -> a (Either b d) (Either c d)
    """  #149 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    @_coconut_match_params('0 func')  #149 (line in Coconut source)
    def left(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
        """
    left :: ArrowChoice a => a b c -> a (Either b d) (Either c d)
    """  #149 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #149 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #149 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #149 (line in Coconut source)
        if not _coconut_match_check_5:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #156 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_19  #156 (line in Coconut source)
                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                    _coconut_match_check_5 = True  #156 (line in Coconut source)
            if _coconut_match_check_5:  #156 (line in Coconut source)
                func = _coconut_match_set_name_func  #156 (line in Coconut source)
                if (defines)(func, "__left__"):  #156 (line in Coconut source)

                    return _coconut_tail_call_of(method(func, "__left__"))()  #156 (line in Coconut source)
                else:  #156 (line in Coconut source)
                    _coconut_match_check_5 = False  #156 (line in Coconut source)

        if not _coconut_match_check_5:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #157 (line in Coconut source)
                if (_is_arrow)(_coconut_match_temp_20):  #157 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_20  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_5 = True  #157 (line in Coconut source)
            if _coconut_match_check_5:  #157 (line in Coconut source)
                func = _coconut_match_set_name_func  #157 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ArrowChoice", func)  #157 (line in Coconut source)

        if not _coconut_match_check_5:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #158 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_21  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_5 = True  #158 (line in Coconut source)
            if _coconut_match_check_5:  #158 (line in Coconut source)
                func = _coconut_match_set_name_func  #158 (line in Coconut source)

                return _coconut_partial(either, _coconut_base_compose(func, (Left, 0, False)), Right)  #158 (line in Coconut source)



        if _coconut_match_check_5 is False:  #149 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def left[A, B, C]', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)




_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #161 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def _mirror(e: Either[_coconut_typevar_A_7, _coconut_typevar_B_7]) -> Either[_coconut_typevar_B_7, _coconut_typevar_A_7]:  #161 (line in Coconut source)
    return _coconut_tail_call_of(either)(Right, Left, e)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mirror)  #161 (line in Coconut source)


if TYPE_CHECKING:  #164 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #164 (line in Coconut source)
    _coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #164 (line in Coconut source)
    _coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #164 (line in Coconut source)
    @_coconut.typing.overload  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def right(func: Kleisli[_coconut_typevar_A_8, _coconut_typevar_B_8]) -> Kleisli[Either[_coconut_typevar_C_7, _coconut_typevar_A_8], Either[_coconut_typevar_C_7, _coconut_typevar_B_8]]:  #164 (line in Coconut source)
        """
    right :: ArrowChoice a => a b c -> a (Either d b) (Either d c)
    """  #164 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #164 (line in Coconut source)
    @_coconut.typing.overload  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def right(func: SupportsAndThen) -> T.Any:  #164 (line in Coconut source)
        """
    right :: ArrowChoice a => a b c -> a (Either d b) (Either d c)
    """  #164 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #164 (line in Coconut source)
    @_coconut.typing.overload  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def right(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_8]) -> _coconut.typing.Callable[[Either[_coconut_typevar_C_7, _coconut_typevar_A_8]], Either[_coconut_typevar_C_7, _coconut_typevar_B_8]]:  #164 (line in Coconut source)
        """
    right :: ArrowChoice a => a b c -> a (Either d b) (Either d c)
    """  #164 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def right(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)
        """
    right :: ArrowChoice a => a b c -> a (Either d b) (Either d c)
    """  #164 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #164 (line in Coconut source)
else:  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    @_coconut_match_params('0 func')  #164 (line in Coconut source)
    def right(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)
        """
    right :: ArrowChoice a => a b c -> a (Either d b) (Either d c)
    """  #164 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #164 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #164 (line in Coconut source)
        if not _coconut_match_check_6:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #171 (line in Coconut source)
                if (_is_arrow)(_coconut_match_temp_22):  #171 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_22  #171 (line in Coconut source)
                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                        _coconut_match_check_6 = True  #171 (line in Coconut source)
            if _coconut_match_check_6:  #171 (line in Coconut source)
                func = _coconut_match_set_name_func  #171 (line in Coconut source)

                return _coconut_tail_call_of((andThen))((andThen)(_mirror, left(func)), _mirror)  #171 (line in Coconut source)

        if not _coconut_match_check_6:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #172 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_23  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_6 = True  #172 (line in Coconut source)
            if _coconut_match_check_6:  #172 (line in Coconut source)
                func = _coconut_match_set_name_func  #172 (line in Coconut source)

                return _coconut_partial(either, Left, _coconut_base_compose(func, (Right, 0, False)))  #172 (line in Coconut source)



        if _coconut_match_check_6 is False:  #164 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def right[A, B, C]', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)




if TYPE_CHECKING:  #175 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #175 (line in Coconut source)
    _coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #175 (line in Coconut source)
    _coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #175 (line in Coconut source)
    _coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #175 (line in Coconut source)
    @_coconut.typing.overload  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def choose(f: SupportsAndThen, g: T.Any) -> T.Any:  #175 (line in Coconut source)
        """
    (+++) :: ArrowChoice a => a b c -> a b' c' -> a (Either b b') (Either c c')
    """  #175 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #175 (line in Coconut source)
    @_coconut.typing.overload  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def choose(f: T.Any, g: SupportsAndThen) -> T.Any:  #175 (line in Coconut source)
        """
    (+++) :: ArrowChoice a => a b c -> a b' c' -> a (Either b b') (Either c c')
    """  #175 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #175 (line in Coconut source)
    @_coconut.typing.overload  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def choose(f: _coconut.typing.Callable[[_coconut_typevar_A_9], _coconut_typevar_B_9], g: _coconut.typing.Callable[[_coconut_typevar_C_8], _coconut_typevar_D_1]) -> _coconut.typing.Callable[[Either[_coconut_typevar_A_9, _coconut_typevar_C_8]], Either[_coconut_typevar_B_9, _coconut_typevar_D_1]]:  #175 (line in Coconut source)
        """
    (+++) :: ArrowChoice a => a b c -> a b' c' -> a (Either b b') (Either c c')
    """  #175 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def choose(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
        """
    (+++) :: ArrowChoice a => a b c -> a b' c' -> a (Either b b') (Either c c')
    """  #175 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #175 (line in Coconut source)
else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('0 f, g')  #175 (line in Coconut source)
    def choose(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
        """
    (+++) :: ArrowChoice a => a b c -> a b' c' -> a (Either b b') (Either c c')
    """  #175 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #175 (line in Coconut source)
        if not _coconut_match_check_7:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #182 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #182 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_24  #182 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_25  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_7 = True  #182 (line in Coconut source)
            if _coconut_match_check_7:  #182 (line in Coconut source)
                f = _coconut_match_set_name_f  #182 (line in Coconut source)
                g = _coconut_match_set_name_g  #182 (line in Coconut source)
                if _is_arrow(f) or _is_arrow(g):  #182 (line in Coconut source)

                    return _coconut_tail_call_of((andThen))(left(liftArrow(f, g)), right(  #182 (line in Coconut source)
                        liftArrow(g, f)))  #183 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    _coconut_match_check_7 = False  #182 (line in Coconut source)

        if not _coconut_match_check_7:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #185 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #185 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_26  #185 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_27  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_7 = True  #185 (line in Coconut source)
            if _coconut_match_check_7:  #185 (line in Coconut source)
                f = _coconut_match_set_name_f  #185 (line in Coconut source)
                g = _coconut_match_set_name_g  #185 (line in Coconut source)

                return _coconut_partial(either, _coconut_base_compose(f, (Left, 0, False)), _coconut_base_compose(g, (Right, 0, False)))  #185 (line in Coconut source)



        if _coconut_match_check_7 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def choose[A, B, C, D]', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




if TYPE_CHECKING:  #188 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #188 (line in Coconut source)
    _coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #188 (line in Coconut source)
    _coconut_typevar_C_9 = _coconut.typing.TypeVar("_coconut_typevar_C_9", infer_variance=True)  #188 (line in Coconut source)
    @_coconut.typing.overload  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    def fanin(f: SupportsAndThen, g: T.Any) -> T.Any:  #188 (line in Coconut source)
        """
    (|||) :: ArrowChoice a => a b d -> a c d -> a (Either b c) d
    """  #188 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #188 (line in Coconut source)
    @_coconut.typing.overload  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    def fanin(f: T.Any, g: SupportsAndThen) -> T.Any:  #188 (line in Coconut source)
        """
    (|||) :: ArrowChoice a => a b d -> a c d -> a (Either b c) d
    """  #188 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #188 (line in Coconut source)
    @_coconut.typing.overload  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    def fanin(f: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_C_9], g: _coconut.typing.Callable[[_coconut_typevar_B_10], _coconut_typevar_C_9]) -> _coconut.typing.Callable[[Either[_coconut_typevar_A_10, _coconut_typevar_B_10]], _coconut_typevar_C_9]:  #188 (line in Coconut source)
        """
    (|||) :: ArrowChoice a => a b d -> a c d -> a (Either b c) d
    """  #188 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    def fanin(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #188 (line in Coconut source)
        """
    (|||) :: ArrowChoice a => a b d -> a c d -> a (Either b c) d
    """  #188 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #188 (line in Coconut source)
else:  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    @_coconut_match_params('0 f, g')  #188 (line in Coconut source)
    def fanin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #188 (line in Coconut source)
        """
    (|||) :: ArrowChoice a => a b d -> a c d -> a (Either b c) d
    """  #188 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #188 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #188 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #188 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #188 (line in Coconut source)
        if not _coconut_match_check_8:  #195 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #195 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #195 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #195 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_28  #195 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_29  #195 (line in Coconut source)
                if not _coconut_match_kwargs:  #195 (line in Coconut source)
                    _coconut_match_check_8 = True  #195 (line in Coconut source)
            if _coconut_match_check_8:  #195 (line in Coconut source)
                f = _coconut_match_set_name_f  #195 (line in Coconut source)
                g = _coconut_match_set_name_g  #195 (line in Coconut source)
                if _is_arrow(f) or _is_arrow(g):  #195 (line in Coconut source)

                    return _coconut_tail_call_of((andThen))(choose(f, g), _coconut_partial(either,  #195 (line in Coconut source)
                        ident, ident))  #196 (line in Coconut source)
                else:  #195 (line in Coconut source)
                    _coconut_match_check_8 = False  #195 (line in Coconut source)

        if not _coconut_match_check_8:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #198 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #198 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_30  #198 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_31  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_8 = True  #198 (line in Coconut source)
            if _coconut_match_check_8:  #198 (line in Coconut source)
                f = _coconut_match_set_name_f  #198 (line in Coconut source)
                g = _coconut_match_set_name_g  #198 (line in Coconut source)

                return _coconut_partial(either, f, g)  #198 (line in Coconut source)


        # ArrowApply:



        if _coconut_match_check_8 is False:  #188 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fanin[A, B, C]', _coconut_match_args, _coconut_match_kwargs)  #188 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #204 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #204 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def app(pair: (_coconut.typing.Tuple[_coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_11], _coconut_typevar_A_11])) -> _coconut_typevar_B_11:  #204 (line in Coconut source)
    """
    app :: ArrowApply a => a (a b c, b) c
    -- as a function, it applies a function to an argument; used with
    --  Kleisli arrows, it applies one of those
    """  #209 (line in Coconut source)
    _coconut_where_f_0, _coconut_where_x_0 = pair  #211 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_f_0)(_coconut_where_x_0)  #210 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(app)  #204 (line in Coconut source)


_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #214 (line in Coconut source)
_coconut_typevar_C_10 = _coconut.typing.TypeVar("_coconut_typevar_C_10", infer_variance=True)  #220 (line in Coconut source)
_coconut_typevar_C_11 = _coconut.typing.TypeVar("_coconut_typevar_C_11", infer_variance=True)  #222 (line in Coconut source)
_coconut_typevar_C_12 = _coconut.typing.TypeVar("_coconut_typevar_C_12", infer_variance=True)  #226 (line in Coconut source)
_coconut_typevar_C_13 = _coconut.typing.TypeVar("_coconut_typevar_C_13", infer_variance=True)  #236 (line in Coconut source)
if TYPE_CHECKING:  #214 (line in Coconut source)
    class _coconut_data_fields_ArrowMonad(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_12]):  #214 (line in Coconut source)
        __match_args__ = ('runArrowMonad',)  #214 (line in Coconut source)
        def __new__(cls, runArrowMonad: 'T.Any') -> 'ArrowMonad[_coconut.typing.Any]':  #214 (line in Coconut source)
            raise _coconut.NotImplementedError()  #214 (line in Coconut source)
        @_coconut.property  #214 (line in Coconut source)
        def runArrowMonad(self) -> 'T.Any':  #214 (line in Coconut source)
            raise _coconut.NotImplementedError()  #214 (line in Coconut source)
else:  #214 (line in Coconut source)
    class _coconut_data_fields_ArrowMonad(_coconut.NamedTuple("ArrowMonad", [("runArrowMonad", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_B_12]):  #214 (line in Coconut source)
        __slots__ = ()  #214 (line in Coconut source)
class ArrowMonad(_coconut_data_fields_ArrowMonad[_coconut_typevar_B_12], Monadic[_coconut_typevar_B_12], _coconut.typing.Generic[_coconut_typevar_B_12]):  #214 (line in Coconut source)
    """
    newtype ArrowMonad a b = ArrowMonad (a () b)
    -- the Monad that any ArrowApply gives
    """  #218 (line in Coconut source)
    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ('runArrowMonad',)  #214 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #214 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #214 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        runArrowMonad: T.Any  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #214 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runArrowMonad,) = _coconut.data_field_getters(1)  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #214 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #214 (line in Coconut source)
        __iter_getitem__ = None  #214 (line in Coconut source)

    @staticmethod  #219 (line in Coconut source)
    def __pure__(x: _coconut_typevar_C_10) -> ArrowMonad[_coconut_typevar_C_10]:  #220 (line in Coconut source)
        return ArrowMonad(const(x))  #220 (line in Coconut source)


    def __fmap__(  #222 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_B_12], _coconut_typevar_C_11]) -> ArrowMonad[_coconut_typevar_C_11]:  #223 (line in Coconut source)
        return ArrowMonad(  #222 (line in Coconut source)
            (andThen)(self.runArrowMonad, func))  #223 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_12], ArrowMonad[_coconut_typevar_C_12]]) -> ArrowMonad[_coconut_typevar_C_12]:  #226 (line in Coconut source)
        return ArrowMonad(  #227 (line in Coconut source)
            (andThen)(  #230 (line in Coconut source)
            (andThen)(  #229 (line in Coconut source)
            self.runArrowMonad,  #228 (line in Coconut source)
            (lambda x: (_unit_arrow(func(x), self), ()))),  #229 (line in Coconut source)
            app))  #230 (line in Coconut source)


    @staticmethod  #233 (line in Coconut source)
    def __empty__() -> ArrowMonad[T.Any]:  #234 (line in Coconut source)
        return ArrowMonad(empty)  #234 (line in Coconut source)


    def __alt__(self, other: ArrowMonad[_coconut_typevar_C_13]) -> ArrowMonad[_coconut.Union[_coconut_typevar_B_12, _coconut_typevar_C_13]]:  #236 (line in Coconut source)
        return ArrowMonad((alt)(self.runArrowMonad, other.runArrowMonad))  #237 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runArrowMonad',))  #237 (line in Coconut source)

@_coconut_tco  #240 (line in Coconut source)
def _unit_arrow(m: ArrowMonad, example: ArrowMonad) -> T.Any:  #240 (line in Coconut source)
    return _coconut_tail_call_of(liftArrow)(m.runArrowMonad, example.runArrowMonad)  #241 (line in Coconut source)


# ArrowZero and ArrowPlus:


#: zeroArrow :: ArrowZero a => a b c
#: -- a placeholder that acts like any ArrowZero, as empty does for
#: --  Alternatives
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unit_arrow)  #240 (line in Coconut source)


zeroArrow: T.Any = empty  #250 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #250 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def plusArrow(f: T.Any, g: T.Any) -> T.Any:  #253 (line in Coconut source)
    """
    (<+>) :: ArrowPlus a => a b c -> a b c -> a b c
    -- (<+> is Prettyprinter's operator here)
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of((alt))(liftArrow(f, g), liftArrow(g, f))  #258 (line in Coconut source)


# ArrowLoop:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plusArrow)  #253 (line in Coconut source)


if TYPE_CHECKING:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    def loop(func: T.Any) -> T.Any:  #264 (line in Coconut source)
        """
    loop :: ArrowLoop a => a (b, d) (c, d) -> a b c
    -- feeds an arrow's second output back in as its second input. Python is
    --  strict, so (as with fix and mfix) the arrow gets a thunk for that
    --  input, which it can only call once the arrow has returned; e.g.
    --      loop(def ((n, rec)) => (() => fac(n), fac) where:
    --          fac = (k => k * rec()(k - 1) if k > 0 else 1))
    --  is a function that returns a thunk for n!
    """  #264 (line in Coconut source)

        _coconut_case_func_0 = func  #275 (line in Coconut source)
        if (defines)(_coconut_case_func_0, "__loop__"):  #275 (line in Coconut source)
            return method(_coconut_case_func_0, "__loop__")()  #275 (line in Coconut source)
        _coconut_case_item_0 = func  #276 (line in Coconut source)
        if _coconut.bool():  #276 (line in Coconut source)
            _coconut_case_func_1 = _coconut_sentinel  #276 (line in Coconut source)
            return noInstance("ArrowLoop", _coconut_case_func_1)  #276 (line in Coconut source)
        _coconut_case_func_2 = _coconut_sentinel  #277 (line in Coconut source)
        def looped(x: T.Any) -> T.Any:  #278 (line in Coconut source)
            knot = _Knot()  #279 (line in Coconut source)
            y, fed_back = _coconut_case_func_2((x, knot))  #280 (line in Coconut source)
            knot.tie(fed_back)  #281 (line in Coconut source)
            return y  #282 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(looped, None, lambda: {"T": lambda: T})  #278 (line in Coconut source)


        return looped  #284 (line in Coconut source)



else:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    @_coconut_match_params('0 func', {"func": 'T.Any', "return": 'T.Any'})  #264 (line in Coconut source)
    def loop(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #264 (line in Coconut source)
        """
    loop :: ArrowLoop a => a (b, d) (c, d) -> a b c
    -- feeds an arrow's second output back in as its second input. Python is
    --  strict, so (as with fix and mfix) the arrow gets a thunk for that
    --  input, which it can only call once the arrow has returned; e.g.
    --      loop(def ((n, rec)) => (() => fac(n), fac) where:
    --          fac = (k => k * rec()(k - 1) if k > 0 else 1))
    --  is a function that returns a thunk for n!
    """  #264 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #264 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #264 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #264 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #264 (line in Coconut source)
        if not _coconut_match_check_9:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #275 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_32  #275 (line in Coconut source)
                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                    _coconut_match_check_9 = True  #275 (line in Coconut source)
            if _coconut_match_check_9:  #275 (line in Coconut source)
                func = _coconut_match_set_name_func  #275 (line in Coconut source)
                if (defines)(func, "__loop__"):  #275 (line in Coconut source)

                    return _coconut_tail_call_of(method(func, "__loop__"))()  #275 (line in Coconut source)
                else:  #275 (line in Coconut source)
                    _coconut_match_check_9 = False  #275 (line in Coconut source)

        if not _coconut_match_check_9:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #276 (line in Coconut source)
                if (_is_arrow)(_coconut_match_temp_33):  #276 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_33  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_9 = True  #276 (line in Coconut source)
            if _coconut_match_check_9:  #276 (line in Coconut source)
                func = _coconut_match_set_name_func  #276 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ArrowLoop", func)  #276 (line in Coconut source)

        if not _coconut_match_check_9:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #277 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #277 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_34  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_9 = True  #277 (line in Coconut source)
            if _coconut_match_check_9:  #277 (line in Coconut source)
                func = _coconut_match_set_name_func  #277 (line in Coconut source)

                def looped(x: T.Any) -> T.Any:  #278 (line in Coconut source)
                    knot = _Knot()  #279 (line in Coconut source)
                    y, fed_back = func((x, knot))  #280 (line in Coconut source)
                    knot.tie(fed_back)  #281 (line in Coconut source)
                    return y  #282 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(looped, None, lambda: {"T": lambda: T})  #278 (line in Coconut source)


                return looped  #284 (line in Coconut source)




        if _coconut_match_check_9 is False:  #264 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def loop', _coconut_match_args, _coconut_match_kwargs)  #264 (line in Coconut source)




runKleisli = ((lambda _coconut_obj: _coconut_obj.runKleisli) if TYPE_CHECKING else _coconut.operator.attrgetter("runKleisli"))  #296 (line in Coconut source)

_coconut_op_U2a_U2a_U2a = split  #298 (line in Coconut source)
_coconut_op_U26_U26_U26 = fanout  #299 (line in Coconut source)
_coconut_op_U2b_U2b_U2b = choose  #300 (line in Coconut source)
_coconut_op_U7c_U7c_U7c = fanin  #301 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def preArrow(f: _coconut.typing.Callable[[T.Any], T.Any], arrow: T.Any) -> T.Any:  #304 (line in Coconut source)
    """
    (^>>) :: Arrow a => (b -> c) -> a c d -> a b d
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(andThen)(liftArrow(f, arrow), arrow)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preArrow)  #304 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def postArrow(arrow: T.Any, f: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #311 (line in Coconut source)
    """
    (>>^) :: Arrow a => a b c -> (c -> d) -> a b d
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(andThen)(arrow, liftArrow(f, arrow))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postArrow)  #311 (line in Coconut source)


_coconut_op_U5e_U3e_U3e = preArrow  #318 (line in Coconut source)
_coconut_op_U3e_U3e_U5e = postArrow  #319 (line in Coconut source)
_coconut_op_U5e_U3c_U3c = lambda f, arrow: postArrow(arrow, f)  #320 (line in Coconut source)
_coconut_op_U3c_U3c_U5e = lambda arrow, f: preArrow(f, arrow)  #321 (line in Coconut source)


__all__ = [  #324 (line in Coconut source)
    "runKleisli",  #325 (line in Coconut source)
    "Kleisli",  #326 (line in Coconut source)
    "andThen",  #327 (line in Coconut source)
    "dot",  #328 (line in Coconut source)
    "arr",  #329 (line in Coconut source)
    "first",  #330 (line in Coconut source)
    "second",  #331 (line in Coconut source)
    "split",  #332 (line in Coconut source)
    "fanout",  #333 (line in Coconut source)
    "returnA",  #334 (line in Coconut source)
    "left",  #335 (line in Coconut source)
    "right",  #336 (line in Coconut source)
    "choose",  #337 (line in Coconut source)
    "fanin",  #338 (line in Coconut source)
    "app",  #339 (line in Coconut source)
    "ArrowMonad",  #340 (line in Coconut source)
    "zeroArrow",  #341 (line in Coconut source)
    "plusArrow",  #342 (line in Coconut source)
    "loop", "_coconut_op_U2a_U2a_U2a", "_coconut_op_U26_U26_U26", "_coconut_op_U2b_U2b_U2b", "_coconut_op_U7c_U7c_U7c",  #343 (line in Coconut source)
    "preArrow",  #348 (line in Coconut source)
    "postArrow", "_coconut_op_U5e_U3e_U3e", "_coconut_op_U3e_U3e_U5e", "_coconut_op_U5e_U3c_U3c", "_coconut_op_U3c_U3c_U5e"]  #349 (line in Coconut source)
