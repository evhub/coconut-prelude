#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x997f3c11

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Machine/Mealy.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Mealy: Mealy machines, which are functions that change each time.

    counted = unfoldMealy((n, x) => ((n, x), n + 1), 0)

    run(source("ab") ~> auto(counted)) == [(0, "a"), (1, "b")]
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import Monadic  #11 (line in Coconut source)
from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.classes import mappend  #11 (line in Coconut source)
from prelude.base.classes import mempty  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #13 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList  #13 (line in Coconut source)
from prelude.Data.List.NonEmpty import toList  #13 (line in Coconut source)
from prelude.Data.Machine.Is import Is  #14 (line in Coconut source)
from prelude.Data.Machine.Is import Refl  #14 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #15 (line in Coconut source)
from prelude.Data.Machine.Type import Later  #15 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #15 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #15 (line in Coconut source)
from prelude.Data.Machine.Type import stopped  #15 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #18 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #18 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #28 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #54 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_data_fields_Mealy(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #18 (line in Coconut source)
        __match_args__ = ('runMealy',)  #18 (line in Coconut source)
        def __new__(cls, runMealy: '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]') -> 'Mealy[_coconut_typevar_A_0, _coconut.typing.Any]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def runMealy(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    class _coconut_data_fields_Mealy(_coconut.NamedTuple("Mealy", [("runMealy", '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #18 (line in Coconut source)
        __slots__ = ()  #18 (line in Coconut source)
class Mealy(_coconut_data_fields_Mealy[_coconut_typevar_A_0, _coconut_typevar_B_0], Monadic[_coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #18 (line in Coconut source)
    """
    newtype Mealy a b = Mealy {runMealy :: a -> (b, Mealy a b)}
    -- a Monad (whose results change along with it), a Profunctor, and an
    --  Arrow: andThen puts two together
    """  #23 (line in Coconut source)

    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('runMealy',)  #18 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #18 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #18 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        runMealy: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runMealy,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #18 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #18 (line in Coconut source)
        __iter_getitem__ = None  #18 (line in Coconut source)

    @staticmethod  #25 (line in Coconut source)
    def __pure__(x: _coconut_typevar_C_0) -> Mealy[T.Any, _coconut_typevar_C_0]:  #26 (line in Coconut source)
        return Mealy(lambda _: (x, Mealy.__pure__(x)))  #26 (line in Coconut source)


    @_coconut_tco  #28 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_1]) -> Mealy[_coconut_typevar_A_0, _coconut_typevar_C_1]:  #28 (line in Coconut source)
        return _coconut_tail_call_of(self.__dimap__)(ident, func)  #28 (line in Coconut source)


    def __ap__(self, other: Mealy[_coconut_typevar_A_0, T.Any]) -> Mealy[_coconut_typevar_A_0, T.Any]:  #30 (line in Coconut source)
        def _coconut_lambda_0(x):  #31 (line in Coconut source)
            func, rest = self.runMealy(x)  #31 (line in Coconut source)
            y, other_rest = other.runMealy(x)  #32 (line in Coconut source)
            return (func(y), rest.__ap__(other_rest))  #33 (line in Coconut source)

        return Mealy(_coconut_lambda_0)  #30 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __bind__(  #36 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], Mealy[_coconut_typevar_A_0, _coconut_typevar_C_2]]) -> Mealy[_coconut_typevar_A_0, _coconut_typevar_C_2]:  #37 (line in Coconut source)
        return _coconut_tail_call_of(_diagonal)(  #36 (line in Coconut source)
            self.__fmap__(func), ())  #37 (line in Coconut source)


    def __dimap__(  #40 (line in Coconut source)
        self,  #41 (line in Coconut source)
        f: _coconut.typing.Callable[[T.Any], T.Any],  #42 (line in Coconut source)
        g: _coconut.typing.Callable[[T.Any], T.Any]  #43 (line in Coconut source)
        ) -> Mealy[T.Any, T.Any]:  #44 (line in Coconut source)
        def _coconut_lambda_1(x):  #45 (line in Coconut source)
            y, rest = self.runMealy(f(x))  #45 (line in Coconut source)
            return (g(y), rest.__dimap__(f, g))  #46 (line in Coconut source)

        return Mealy(_coconut_lambda_1)  #44 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Mealy[T.Any, T.Any]:  #50 (line in Coconut source)
        return Mealy(  #50 (line in Coconut source)
            lambda x: (func(x), Mealy.__arr__(func)))  #51 (line in Coconut source)


    def __andThen__(self, other: Mealy[_coconut_typevar_B_0, _coconut_typevar_C_3]) -> Mealy[_coconut_typevar_A_0, _coconut_typevar_C_3]:  #54 (line in Coconut source)
        def _coconut_lambda_2(x):  #55 (line in Coconut source)
            y, rest = self.runMealy(x)  #55 (line in Coconut source)
            z, other_rest = other.runMealy(y)  #56 (line in Coconut source)
            return (z, rest.__andThen__(other_rest))  #57 (line in Coconut source)

        return Mealy(_coconut_lambda_2)  #54 (line in Coconut source)


    def __first__(self) -> Mealy[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any]), (_coconut.typing.Tuple[_coconut_typevar_B_0, T.Any])]:  #60 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #60 (line in Coconut source)
        def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #60 (line in Coconut source)
                _coconut_match_set_name_z = _coconut.unmatched  #60 (line in Coconut source)
                x = _coconut.unmatched  #60 (line in Coconut source)
                z = _coconut.unmatched  #60 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)
            if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #60 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #60 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #60 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #60 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_match_temp_0[1]  #60 (line in Coconut source)
            if _coconut_match_kwargs:  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
            x = _coconut_match_set_name_x  #60 (line in Coconut source)
            z = _coconut_match_set_name_z  #60 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #60 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, z))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #60 (line in Coconut source)
            y, rest = self.runMealy(x)  #61 (line in Coconut source)
            return ((y, z), rest.__first__())  #62 (line in Coconut source)

        return Mealy(_coconut_lambda_3)  #60 (line in Coconut source)


    def __left__(self) -> Mealy[Either[_coconut_typevar_A_0, T.Any], Either[_coconut_typevar_B_0, T.Any]]:  #65 (line in Coconut source)
        def _coconut_lambda_4(x):  #66 (line in Coconut source)
            (y, rest) = self.runMealy(x.x) if (isinstance)(x, Left) else (None, self)  #66 (line in Coconut source)
            return (Left(y) if (isinstance)(x, Left) else x, rest.__left__())  #67 (line in Coconut source)

        return Mealy(_coconut_lambda_4)  #65 (line in Coconut source)


    @staticmethod  #70 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def __app__() -> Mealy[T.Any, T.Any]:  #71 (line in Coconut source)
        return _coconut_tail_call_of(_apply)(())  #71 (line in Coconut source)


    def __cosieve__(self, xs: NonEmpty[_coconut_typevar_A_0]) -> _coconut_typevar_B_0:  #73 (line in Coconut source)
        return driveMealy(  #73 (line in Coconut source)
            self, toList(xs)[:-1], toList(xs)[-1]  #74 (line in Coconut source)
            )[0]  #75 (line in Coconut source)


    @staticmethod  #77 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def __cotabulate__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Mealy[T.Any, T.Any]:  #78 (line in Coconut source)
        return _coconut_tail_call_of(_tabulated)(  #78 (line in Coconut source)
            func, ())  #79 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __closed__(self) -> Mealy[T.Any, T.Any]:  #82 (line in Coconut source)
        return _coconut_tail_call_of(Mealy.__cotabulate__)(  #83 (line in Coconut source)
            lambda funcs: lambda x: self.__cosieve__(fmap(lambda func: func(x), funcs)))  #84 (line in Coconut source)


    def __mappend__(self, other: Mealy[T.Any, T.Any]) -> Mealy[_coconut_typevar_A_0, _coconut_typevar_B_0]:  #87 (line in Coconut source)
        def _coconut_lambda_5(x):  #88 (line in Coconut source)
            y, rest = self.runMealy(x)  #88 (line in Coconut source)
            z, other_rest = other.runMealy(x)  #89 (line in Coconut source)
            return ((mappend)(y, z), rest.__mappend__(other_rest))  #90 (line in Coconut source)

        return Mealy(_coconut_lambda_5)  #87 (line in Coconut source)


    @staticmethod  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def __mempty__() -> Mealy[T.Any, T.Any]:  #94 (line in Coconut source)
        return _coconut_tail_call_of(Mealy.__pure__)(mempty)  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __auto__(self) -> MachineT[Is[_coconut_typevar_A_0], _coconut_typevar_B_0]:  #96 (line in Coconut source)
        @_coconut_tco  #97 (line in Coconut source)
        def _coconut_where_on_input_0(x: T.Any) -> T.Any:  #98 (line in Coconut source)
            _coconut_where_y_0, _coconut_where_rest_0 = self.runMealy(x)  #100 (line in Coconut source)

            return _coconut_tail_call_of(Yield)(_coconut_where_y_0, Later(lambda: _coconut_where_rest_0.__auto__()))  #99 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_on_input_0, None, lambda: {"T": lambda: T})  #98 (line in Coconut source)


        return _coconut_tail_call_of(Await)(_coconut_where_on_input_0, Refl, stopped)  #97 (line in Coconut source)


    def __repr__(self) -> str:  #102 (line in Coconut source)
        return "<Mealy>"  #102 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runMealy',))  #102 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #105 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def driveMealy(m: Mealy[_coconut_typevar_A_1, _coconut_typevar_B_1], xs: _coconut.typing.Sequence[_coconut_typevar_A_1], x: _coconut_typevar_A_1) -> (_coconut.typing.Tuple[_coconut_typevar_B_1, Mealy[_coconut_typevar_A_1, _coconut_typevar_B_1]]):  #105 (line in Coconut source)
    """
    driveMealy :: Mealy a b -> Seq a -> a -> (b, Mealy a b)
    -- what a machine gives for x, after all of xs, and what it is then
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(reduce(lambda m, x: m.runMealy(x)[1], xs, m).runMealy)(x)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(driveMealy)  #105 (line in Coconut source)


def _diagonal(  #113 (line in Coconut source)
    m: Mealy[T.Any, T.Any],  #114 (line in Coconut source)
    before: T.Tuple[T.Any, ...]  #115 (line in Coconut source)
    ) -> Mealy[T.Any, T.Any]:  #116 (line in Coconut source)
    """The result of each machine that m gives, for all of the inputs so far."""  #117 (line in Coconut source)
    def _coconut_lambda_6(x):  #119 (line in Coconut source)
        inner, rest = m.runMealy(x)  #119 (line in Coconut source)
        return (driveMealy(inner, before, x)[0], _diagonal(rest, (*before, x)))  #120 (line in Coconut source)

    return Mealy(_coconut_lambda_6)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_diagonal)  #113 (line in Coconut source)


def _apply(before: T.Tuple[T.Any, ...]) -> Mealy[T.Any, T.Any]:  #124 (line in Coconut source)
    if TYPE_CHECKING:  #125 (line in Coconut source)
        _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([((driveMealy(m, before, x)[0], _apply((*before, x)))) for [m, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #125 (line in Coconut source)
    else:  #125 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #125 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_set_name_m = _coconut.unmatched  #125 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #125 (line in Coconut source)
                m = _coconut.unmatched  #125 (line in Coconut source)
                x = _coconut.unmatched  #125 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #125 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((m, x))', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #125 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #125 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((m, x))', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_match_temp_1[0]  #125 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[1]  #125 (line in Coconut source)
            if _coconut_match_kwargs:  #125 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((m, x))', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)
            m = _coconut_match_set_name_m  #125 (line in Coconut source)
            x = _coconut_match_set_name_x  #125 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #125 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((m, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)
            return (driveMealy(m, before, x)[0], _apply((*before, x)))  #125 (line in Coconut source)

    return Mealy(((lambda _coconut_lambda_arg_0: ([((driveMealy(m, before, x)[0], _apply((*before, x)))) for [m, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply)  #124 (line in Coconut source)


def _tabulated(  #128 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #129 (line in Coconut source)
    before: T.Tuple[T.Any, ...]  #130 (line in Coconut source)
    ) -> Mealy[T.Any, T.Any]:  #131 (line in Coconut source)
    return Mealy(lambda x: (func(fromList((*before, x))), _tabulated(func, (*before, x))))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tabulated)  #128 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #135 (line in Coconut source)

def unfoldMealy(func: _coconut.typing.Callable[[_coconut_typevar_S_0, T.Any], (_coconut.typing.Tuple[_coconut_typevar_B_2, _coconut_typevar_S_0])], state: _coconut_typevar_S_0) -> Mealy[T.Any, _coconut_typevar_B_2]:  #135 (line in Coconut source)
    """
    unfoldMealy :: (s -> a -> (b, s)) -> s -> Mealy a b
    """  #138 (line in Coconut source)
    def _coconut_lambda_8(x):  #140 (line in Coconut source)
        y, after = func(state, x)  #140 (line in Coconut source)
        return (y, unfoldMealy(func, after))  #141 (line in Coconut source)

    return Mealy(_coconut_lambda_8)  #139 (line in Coconut source)


#: logMealy :: Semigroup a => Mealy a a
#: -- everything it has been given, put together
if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldMealy)  #135 (line in Coconut source)


logMealy: Mealy[T.Any, T.Any] = Mealy(  #147 (line in Coconut source)
    lambda x: (x, unfoldMealy((lambda so_far, y: (both := (mappend)(so_far, y), both)), x)))  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)


__all__ = [  #152 (line in Coconut source)
    "Mealy",  #153 (line in Coconut source)
    "driveMealy",  #154 (line in Coconut source)
    "unfoldMealy",  #155 (line in Coconut source)
    "logMealy"]  #156 (line in Coconut source)
