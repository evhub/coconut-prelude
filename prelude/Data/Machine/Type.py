#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb373a714

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Data/Machine/Type.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Type (the machines package): machines, which ask for inputs, and
give outputs.

A MachineT[K, O] gives Os, and asks for inputs with requests of type K, such as
Is[A] for a machine with one input (a Process), or T[A, B] for one with two (a
Tee). A machine that never asks for anything is a Source. It's one of

    Stop()                          -- it has finished
    Yield(output, rest)             -- it gives an output
    Await(func, request, otherwise) -- it goes on with func(input), or if there
                                    --  isn't any more input, with otherwise
    Later(get)                      -- it's get(), once that's needed
    Acting(action)                  -- it's what the action results in

so that machines can be infinite, and only do what they need to when they need
to. In Haskell, a MachineT m k o holds an action of m whose result is one of the
first three (which is what runMachineT gives).

Machines can be written as they are here, but it's easier with a plan
(Data.Machine.Plan), or out of others (Data.Machine.Process).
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



if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #24 (line in Coconut source)

from prelude.base.classes import asTypeOf  #26 (line in Coconut source)
from prelude.base.classes import Pure as _PurePlaceholder  #26 (line in Coconut source)
from prelude.base.classes import bind  #26 (line in Coconut source)
from prelude.base.classes import fmap  #26 (line in Coconut source)
from prelude.base.classes import pure  #26 (line in Coconut source)
from prelude.base.types import Either  #27 (line in Coconut source)
from prelude.base.types import Left  #27 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import Right  #27 (line in Coconut source)
from prelude.base.types import maybe  #27 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #28 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #28 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_MachineT: 'MachineT[_coconut.typing.Any, _coconut.typing.Any]'  #31 (line in Coconut source)
class _coconut_union_MachineT(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #31 (line in Coconut source)
    """
    newtype MachineT m k o = MachineT {runMachineT :: m (Step k o (MachineT m k o))}
    data Step k o r = Stop | Yield o r | forall t. Await (t -> r) (k t) r
    """  #35 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_MachineT[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #31 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MachineT[_coconut.typing.Any, _coconut.typing.Any]]]'  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        _coconut_union_variants = ('Stop', 'Yield', 'Await', 'Later', 'Acting')  #31 (line in Coconut source)

    @_coconut_tco  #43 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[Stop[_coconut_typevar_K_0, _coconut_typevar_O_0], Yield[_coconut_typevar_K_0, _coconut_typevar_O_0], Await[_coconut_typevar_K_0, _coconut_typevar_O_0], Later[_coconut_typevar_K_0, _coconut_typevar_O_0], Acting[_coconut_typevar_K_0, _coconut_typevar_O_0]], func: _coconut.typing.Callable[[_coconut_typevar_O_0], _coconut_typevar_P_0]) -> MachineT[_coconut_typevar_K_0, _coconut_typevar_P_0]:  # pyright: ignore[reportGeneralTypeIssues]  #43 (line in Coconut source)
        return _coconut_tail_call_of(_map)(func, self)  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[Stop[_coconut_typevar_K_0, _coconut_typevar_O_0], Yield[_coconut_typevar_K_0, _coconut_typevar_O_0], Await[_coconut_typevar_K_0, _coconut_typevar_O_0], Later[_coconut_typevar_K_0, _coconut_typevar_O_0], Acting[_coconut_typevar_K_0, _coconut_typevar_O_0]], other: MachineT[_coconut_typevar_K_0, _coconut_typevar_P_1]) -> MachineT[_coconut_typevar_K_0, _coconut.typing.Union[_coconut_typevar_O_0, _coconut_typevar_P_1]]:  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
        return _coconut_tail_call_of(_after)(self, other)  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    def __mempty__() -> MachineT[T.Any, T.Any]:  #48 (line in Coconut source)
        return Stop()  #48 (line in Coconut source)


    def __toList__(self: _coconut.typing.Union[Stop[_coconut_typevar_K_0, _coconut_typevar_O_0], Yield[_coconut_typevar_K_0, _coconut_typevar_O_0], Await[_coconut_typevar_K_0, _coconut_typevar_O_0], Later[_coconut_typevar_K_0, _coconut_typevar_O_0], Acting[_coconut_typevar_K_0, _coconut_typevar_O_0]]) -> T.Iterator[_coconut_typevar_O_0]:  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
        return iter(unfold(_next_output, self))  #50 (line in Coconut source)


    def __bool__(self: _coconut.typing.Union[Stop[_coconut_typevar_K_0, _coconut_typevar_O_0], Yield[_coconut_typevar_K_0, _coconut_typevar_O_0], Await[_coconut_typevar_K_0, _coconut_typevar_O_0], Later[_coconut_typevar_K_0, _coconut_typevar_O_0], Acting[_coconut_typevar_K_0, _coconut_typevar_O_0]]) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
        return True  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __hoist__(self: _coconut.typing.Union[Stop[_coconut_typevar_K_0, _coconut_typevar_O_0], Yield[_coconut_typevar_K_0, _coconut_typevar_O_0], Await[_coconut_typevar_K_0, _coconut_typevar_O_0], Later[_coconut_typevar_K_0, _coconut_typevar_O_0], Acting[_coconut_typevar_K_0, _coconut_typevar_O_0]], nat: _coconut.typing.Callable[[T.Any], T.Any]) -> MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]:  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
        return _coconut_tail_call_of(fitM)(nat, self)  #54 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[Stop[_coconut_typevar_K_0, _coconut_typevar_O_0], Yield[_coconut_typevar_K_0, _coconut_typevar_O_0], Await[_coconut_typevar_K_0, _coconut_typevar_O_0], Later[_coconut_typevar_K_0, _coconut_typevar_O_0], Acting[_coconut_typevar_K_0, _coconut_typevar_O_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
        return "<MachineT>"  #56 (line in Coconut source)


#: type Machine k o = forall m. Monad m => MachineT m k o

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #31 (line in Coconut source)
_coconut.class_named(_coconut_py_str('MachineT'))(_coconut_union_MachineT)  #31 (line in Coconut source)
class Stop(_coconut_union_MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0], _coconut.collections.namedtuple("Stop", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_Yield(_coconut.typing.Tuple['_coconut_typevar_O_0', 'MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #37 (line in Coconut source)
        __match_args__ = ('output', 'rest')  #37 (line in Coconut source)
        def __new__(cls, output: '_coconut_typevar_O_0', rest: 'MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]'):  #37 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def output(self) -> '_coconut_typevar_O_0':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def rest(self) -> 'MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_Yield(_coconut.typing.NamedTuple("Yield", [("output", '_coconut_typevar_O_0'), ("rest", 'MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class Yield(_coconut_union_MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0], _coconut_data_fields_Yield[_coconut_typevar_K_0, _coconut_typevar_O_0], _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('output', 'rest')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        output: _coconut_typevar_O_0  #37 (line in Coconut source)
        rest: MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (output, rest,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('output', 'rest'))  #37 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    class _coconut_data_fields_Await(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]', 'T.Any', 'MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #38 (line in Coconut source)
        __match_args__ = ('func', 'request', 'otherwise')  #38 (line in Coconut source)
        def __new__(cls, func: '_coconut.typing.Callable[[T.Any], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]', request: 'T.Any', otherwise: 'MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]'):  #38 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def request(self) -> 'T.Any':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def otherwise(self) -> 'MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    class _coconut_data_fields_Await(_coconut.typing.NamedTuple("Await", [("func", '_coconut.typing.Callable[[T.Any], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]'), ("request", 'T.Any'), ("otherwise", 'MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #38 (line in Coconut source)
        __slots__ = ()  #38 (line in Coconut source)
class Await(_coconut_union_MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0], _coconut_data_fields_Await[_coconut_typevar_K_0, _coconut_typevar_O_0], _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('func', 'request', 'otherwise')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]  #38 (line in Coconut source)
        request: T.Any  #38 (line in Coconut source)
        otherwise: MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, request, otherwise,) = _coconut.data_field_getters(3)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'request', 'otherwise'))  #38 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_Later(_coconut.typing.Tuple['_coconut.typing.Callable[[], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #39 (line in Coconut source)
        __match_args__ = ('get',)  #39 (line in Coconut source)
        def __new__(cls, get: '_coconut.typing.Callable[[], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def get(self) -> '_coconut.typing.Callable[[], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_Later(_coconut.typing.NamedTuple("Later", [("get", '_coconut.typing.Callable[[], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class Later(_coconut_union_MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0], _coconut_data_fields_Later[_coconut_typevar_K_0, _coconut_typevar_O_0], _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('get',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        get: _coconut.typing.Callable[[], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (get,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('get',))  #39 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_fields_Acting(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #40 (line in Coconut source)
        __match_args__ = ('action',)  #40 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'Acting[_coconut.typing.Any, _coconut.typing.Any]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def action(self) -> 'T.Any':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_Acting(_coconut.typing.NamedTuple("Acting", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
class Acting(_coconut_union_MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0], _coconut_data_fields_Acting[_coconut_typevar_K_0, _coconut_typevar_O_0], _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('action',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        action: T.Any  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #40 (line in Coconut source)

if TYPE_CHECKING:  #31 (line in Coconut source)
    MachineT = _coconut.typing.Union[Stop[_coconut_typevar_K_0, _coconut_typevar_O_0], Yield[_coconut_typevar_K_0, _coconut_typevar_O_0], Await[_coconut_typevar_K_0, _coconut_typevar_O_0], Later[_coconut_typevar_K_0, _coconut_typevar_O_0], Acting[_coconut_typevar_K_0, _coconut_typevar_O_0]]  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _coconut_union_MachineT.__union_variants__ = (Stop, Yield, Await, Later, Acting)  #31 (line in Coconut source)
    _coconut_union_MachineT.__union__ = _coconut_union_MachineT  #31 (line in Coconut source)
    MachineT = _coconut_union_MachineT  #31 (line in Coconut source)

_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #60 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #60 (line in Coconut source)
if TYPE_CHECKING:  #60 (line in Coconut source)
    Machine = _coconut.TypeAliasType("Machine", 'MachineT[_coconut_typevar_K_1, _coconut_typevar_O_1]', type_params=(_coconut_typevar_K_1, _coconut_typevar_O_1,))  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    Machine = _coconut_type_alias('Machine', 'MachineT[_coconut_typevar_K_1, _coconut_typevar_O_1]', _coconut.globals(), None, None, (_coconut_typevar_K_1, _coconut_typevar_O_1,))  #60 (line in Coconut source)

if TYPE_CHECKING:  #61 (line in Coconut source)
    _M = _coconut.TypeAliasType("_M", 'MachineT[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    _M = _coconut_type_alias('_M', 'MachineT[T.Any, T.Any]', _coconut.globals())  #61 (line in Coconut source)



@_coconut_tco  #64 (line in Coconut source)
def force(m: _M) -> _M:  #64 (line in Coconut source)
    """What a machine is, once it's needed: anything but a Later."""  #65 (line in Coconut source)
    while True:  #64 (line in Coconut source)
        _coconut_case_match_to_0 = m  #65 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #67 (line in Coconut source)
        if TYPE_CHECKING:  #67 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #67 (line in Coconut source)
            _coconut_match_set_name_get = _coconut_sentinel  #67 (line in Coconut source)
            get = _coconut_sentinel  #67 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Later):  #67 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Later and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Later, 'Later', 1)  #67 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #67 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_0[0]  #67 (line in Coconut source)
                _coconut_case_match_check_0 = True  #67 (line in Coconut source)
        if _coconut_case_match_check_0:  #67 (line in Coconut source)
            get = _coconut_match_set_name_get  #67 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #67 (line in Coconut source)
            try:  #68 (line in Coconut source)
                _coconut_tre_check_0 = force is _coconut_recursive_func_0  #68 (line in Coconut source)
            except _coconut.NameError:  #68 (line in Coconut source)
                _coconut_tre_check_0 = False  #68 (line in Coconut source)
            if _coconut_tre_check_0:  #68 (line in Coconut source)
                (m,) = (get(),)  #68 (line in Coconut source)
                continue  #68 (line in Coconut source)
            else:  #68 (line in Coconut source)
                return _coconut_tail_call_of(force)(get())  #68 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #69 (line in Coconut source)
            if TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #69 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #69 (line in Coconut source)
                inner = _coconut_sentinel  #69 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Acting):  #69 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Acting and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Acting, 'Acting', 1)  #69 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #69 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1[0]  #69 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, _PurePlaceholder):  #69 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, _PurePlaceholder, '_PurePlaceholder', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #69 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_3[0]  #69 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_case_match_check_0:  #69 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #69 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #69 (line in Coconut source)
                try:  #70 (line in Coconut source)
                    _coconut_tre_check_0 = force is _coconut_recursive_func_0  #70 (line in Coconut source)
                except _coconut.NameError:  #70 (line in Coconut source)
                    _coconut_tre_check_0 = False  #70 (line in Coconut source)
                if _coconut_tre_check_0:  #70 (line in Coconut source)
                    (m,) = (inner,)  #70 (line in Coconut source)
                    continue  #70 (line in Coconut source)
                else:  #70 (line in Coconut source)
                    return _coconut_tail_call_of(force)(inner)  #70 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #71 (line in Coconut source)
            if TYPE_CHECKING:  #71 (line in Coconut source)
                try: assert not _coconut.isinstance(m, Later)  #71 (line in Coconut source)
                finally: pass  #71 (line in Coconut source)
            return m  #72 (line in Coconut source)
        return None  #64 (line in Coconut source)

_coconut_recursive_func_0 = force  #64 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(force)  #64 (line in Coconut source)


def acting(action: T.Any, func: _coconut.typing.Callable[[T.Any], _M]) -> _M:  #75 (line in Coconut source)
    """A machine that's func(m) for the machine m that an action results in."""  #76 (line in Coconut source)
    return Acting(fmap(func, action))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acting)  #75 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def _map(func: _coconut.typing.Callable[[T.Any], T.Any], m: _M) -> _M:  #80 (line in Coconut source)
    _coconut_case_match_to_1 = m  #81 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #82 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #82 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #82 (line in Coconut source)
        x = _coconut_sentinel  #82 (line in Coconut source)
        rest = _coconut_sentinel  #82 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Yield):  #82 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Yield and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, Yield, 'Yield', 2)  #82 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #82 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #82 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_4[1]  #82 (line in Coconut source)
            _coconut_case_match_check_1 = True  #82 (line in Coconut source)
    if _coconut_case_match_check_1:  #82 (line in Coconut source)
        x = _coconut_match_set_name_x  #82 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #82 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #82 (line in Coconut source)
        return Yield(func(x), Later(lambda: _map(func, rest)))  #83 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #84 (line in Coconut source)
        if TYPE_CHECKING:  #84 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #84 (line in Coconut source)
            _coconut_match_set_name_use = _coconut_sentinel  #84 (line in Coconut source)
            _coconut_match_set_name_request = _coconut_sentinel  #84 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_sentinel  #84 (line in Coconut source)
            use = _coconut_sentinel  #84 (line in Coconut source)
            request = _coconut_sentinel  #84 (line in Coconut source)
            otherwise = _coconut_sentinel  #84 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Await):  #84 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Await and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, Await, 'Await', 3)  #84 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #84 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_5[0]  #84 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_5[1]  #84 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_5[2]  #84 (line in Coconut source)
                _coconut_case_match_check_1 = True  #84 (line in Coconut source)
        if _coconut_case_match_check_1:  #84 (line in Coconut source)
            use = _coconut_match_set_name_use  #84 (line in Coconut source)
            request = _coconut_match_set_name_request  #84 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #84 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #84 (line in Coconut source)
            return Await(lambda x: _map(func, use(x)), request, Later(lambda: _map(func, otherwise)))  #85 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #86 (line in Coconut source)
            _coconut_match_set_name_get = _coconut_sentinel  #86 (line in Coconut source)
            get = _coconut_sentinel  #86 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Later):  #86 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Later and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Later, 'Later', 1)  #86 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #86 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_6[0]  #86 (line in Coconut source)
                _coconut_case_match_check_1 = True  #86 (line in Coconut source)
        if _coconut_case_match_check_1:  #86 (line in Coconut source)
            get = _coconut_match_set_name_get  #86 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #86 (line in Coconut source)
            return Later(lambda: _map(func, get()))  #87 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #88 (line in Coconut source)
        if TYPE_CHECKING:  #88 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #88 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #88 (line in Coconut source)
            action = _coconut_sentinel  #88 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Acting):  #88 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Acting and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Acting, 'Acting', 1)  #88 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #88 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_7[0]  #88 (line in Coconut source)
                _coconut_case_match_check_1 = True  #88 (line in Coconut source)
        if _coconut_case_match_check_1:  #88 (line in Coconut source)
            action = _coconut_match_set_name_action  #88 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #88 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_partial(_map, func))  #89 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #90 (line in Coconut source)
        if TYPE_CHECKING:  #90 (line in Coconut source)
            try: assert not _coconut.isinstance(m, (Yield, Await, Later, Acting))  #90 (line in Coconut source)
            finally: pass  #90 (line in Coconut source)
        return m  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #80 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _after(m: _M, other: _M) -> _M:  #94 (line in Coconut source)
    """m, and then other."""  #95 (line in Coconut source)
    _coconut_case_match_to_2 = m  #96 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #97 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #97 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #97 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #97 (line in Coconut source)
        x = _coconut_sentinel  #97 (line in Coconut source)
        rest = _coconut_sentinel  #97 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Yield):  #97 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Yield and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, Yield, 'Yield', 2)  #97 (line in Coconut source)
        if _coconut_match_temp_8 is not None:  #97 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #97 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_8[1]  #97 (line in Coconut source)
            _coconut_case_match_check_2 = True  #97 (line in Coconut source)
    if _coconut_case_match_check_2:  #97 (line in Coconut source)
        x = _coconut_match_set_name_x  #97 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #97 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #97 (line in Coconut source)
        return Yield(x, Later(lambda: _after(rest, other)))  #98 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #99 (line in Coconut source)
        if TYPE_CHECKING:  #99 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #99 (line in Coconut source)
            _coconut_match_set_name_use = _coconut_sentinel  #99 (line in Coconut source)
            _coconut_match_set_name_request = _coconut_sentinel  #99 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_sentinel  #99 (line in Coconut source)
            use = _coconut_sentinel  #99 (line in Coconut source)
            request = _coconut_sentinel  #99 (line in Coconut source)
            otherwise = _coconut_sentinel  #99 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Await):  #99 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Await and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, Await, 'Await', 3)  #99 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #99 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_9[0]  #99 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_9[1]  #99 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_9[2]  #99 (line in Coconut source)
                _coconut_case_match_check_2 = True  #99 (line in Coconut source)
        if _coconut_case_match_check_2:  #99 (line in Coconut source)
            use = _coconut_match_set_name_use  #99 (line in Coconut source)
            request = _coconut_match_set_name_request  #99 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #99 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #99 (line in Coconut source)
            return Await(lambda x: _after(use(x), other), request, Later(lambda: _after(otherwise, other)))  #100 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #101 (line in Coconut source)
        if TYPE_CHECKING:  #101 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #101 (line in Coconut source)
            _coconut_match_set_name_get = _coconut_sentinel  #101 (line in Coconut source)
            get = _coconut_sentinel  #101 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Later):  #101 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Later and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Later, 'Later', 1)  #101 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #101 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_10[0]  #101 (line in Coconut source)
                _coconut_case_match_check_2 = True  #101 (line in Coconut source)
        if _coconut_case_match_check_2:  #101 (line in Coconut source)
            get = _coconut_match_set_name_get  #101 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #101 (line in Coconut source)
            return Later(lambda: _after(get(), other))  #102 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #103 (line in Coconut source)
        if TYPE_CHECKING:  #103 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #103 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #103 (line in Coconut source)
            action = _coconut_sentinel  #103 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Acting):  #103 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Acting and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Acting, 'Acting', 1)  #103 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #103 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_11[0]  #103 (line in Coconut source)
                _coconut_case_match_check_2 = True  #103 (line in Coconut source)
        if _coconut_case_match_check_2:  #103 (line in Coconut source)
            action = _coconut_match_set_name_action  #103 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #103 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(_after, {1: other}, 2, ()))  #104 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #105 (line in Coconut source)
        return other  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #94 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def _next_output(m: _M) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _M])]:  #109 (line in Coconut source)
    """The next output of a machine without any effects or inputs, and the rest of it."""  #110 (line in Coconut source)
    while True:  #109 (line in Coconut source)
        _coconut_case_match_to_3 = force(m)  #110 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #112 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #112 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #112 (line in Coconut source)
            x = _coconut_sentinel  #112 (line in Coconut source)
            rest = _coconut_sentinel  #112 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Yield):  #112 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is Yield and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, Yield, 'Yield', 2)  #112 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #112 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12[0]  #112 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_12[1]  #112 (line in Coconut source)
                _coconut_case_match_check_3 = True  #112 (line in Coconut source)
        if _coconut_case_match_check_3:  #112 (line in Coconut source)
            x = _coconut_match_set_name_x  #112 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #112 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #112 (line in Coconut source)
            return (x, rest)  #113 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #114 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_sentinel  #114 (line in Coconut source)
                otherwise = _coconut_sentinel  #114 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Await):  #114 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is Await and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, Await, 'Await', 3)  #114 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #114 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_13[2]  #114 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #114 (line in Coconut source)
            if _coconut_case_match_check_3:  #114 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #114 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #114 (line in Coconut source)
                try:  #115 (line in Coconut source)
                    _coconut_tre_check_0 = _next_output is _coconut_recursive_func_1  #115 (line in Coconut source)
                except _coconut.NameError:  #115 (line in Coconut source)
                    _coconut_tre_check_0 = False  #115 (line in Coconut source)
                if _coconut_tre_check_0:  #115 (line in Coconut source)
                    (m,) = (otherwise,)  #115 (line in Coconut source)
                    continue  #115 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    return _coconut_tail_call_of(_next_output)(otherwise)  #115 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #116 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #116 (line in Coconut source)
                action = _coconut_sentinel  #116 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Acting):  #116 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is Acting and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, Acting, 'Acting', 1)  #116 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #116 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_14[0]  #116 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #116 (line in Coconut source)
            if _coconut_case_match_check_3:  #116 (line in Coconut source)
                action = _coconut_match_set_name_action  #116 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #116 (line in Coconut source)
                try:  #117 (line in Coconut source)
                    _coconut_tre_check_0 = _next_output is _coconut_recursive_func_1  #117 (line in Coconut source)
                except _coconut.NameError:  #117 (line in Coconut source)
                    _coconut_tre_check_0 = False  #117 (line in Coconut source)
                if _coconut_tre_check_0:  #117 (line in Coconut source)
                    (m,) = (runIdentity((asTypeOf)(action, Identity(None))),)  #117 (line in Coconut source)
                    continue  #117 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    return _coconut_tail_call_of(_next_output)(runIdentity((asTypeOf)(action, Identity(None))))  #117 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #118 (line in Coconut source)
            return None  #119 (line in Coconut source)
        return None  #109 (line in Coconut source)




_coconut_recursive_func_1 = _next_output  #109 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_output)  #109 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def runMachineT(m: _M) -> T.Any:  #125 (line in Coconut source)
    """
    runMachineT :: MachineT m k o -> m (Step k o (MachineT m k o))
    -- an action that gives a Stop, a Yield, or an Await
    """  #129 (line in Coconut source)
    _coconut_case_match_to_4 = force(m)  #130 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #131 (line in Coconut source)
    if TYPE_CHECKING:  #131 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #131 (line in Coconut source)
        _coconut_match_set_name_action = _coconut_sentinel  #131 (line in Coconut source)
        action = _coconut_sentinel  #131 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Acting):  #131 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is Acting and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, Acting, 'Acting', 1)  #131 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #131 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_match_temp_15[0]  #131 (line in Coconut source)
            _coconut_case_match_check_4 = True  #131 (line in Coconut source)
    if _coconut_case_match_check_4:  #131 (line in Coconut source)
        action = _coconut_match_set_name_action  #131 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #131 (line in Coconut source)
        return _coconut_tail_call_of((bind))(action, runMachineT)  #132 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #133 (line in Coconut source)
        if TYPE_CHECKING:  #133 (line in Coconut source)
            step = _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #133 (line in Coconut source)
            try: assert not _coconut.isinstance(_coconut_case_match_to_4, Acting)  #133 (line in Coconut source)
            finally: pass  #133 (line in Coconut source)
        step = _coconut_case_match_to_4  #133 (line in Coconut source)
        return _coconut_tail_call_of(pure)(step)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMachineT)  #125 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #137 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def runMachine(m: MachineT[_coconut_typevar_K_2, _coconut_typevar_O_2]) -> MachineT[_coconut_typevar_K_2, _coconut_typevar_O_2]:  #137 (line in Coconut source)
    """
    runMachine :: MachineT Identity k o -> Step k o (MachineT Identity k o)
    -- a Stop, a Yield, or an Await, for a machine that hasn't got any effects
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)((asTypeOf)(runMachineT(m), Identity(None)))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMachine)  #137 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def foldlT(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, m: _M) -> T.Any:  #145 (line in Coconut source)
    """
    foldlT :: Monad m => (b -> o -> b) -> b -> MachineT m k o -> m b
    -- a machine's outputs, put together from the left. (It's run without any
    --  input, as all of these do.)
    """  #150 (line in Coconut source)
    while True:  #145 (line in Coconut source)
        _coconut_case_match_to_5 = m  #150 (line in Coconut source)
        _coconut_case_match_check_5 = False  # type: _coconut.bool  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #152 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #152 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #152 (line in Coconut source)
            y = _coconut_sentinel  #152 (line in Coconut source)
            rest = _coconut_sentinel  #152 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Yield):  #152 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is Yield and _coconut.len(_coconut_case_match_to_5) == 2 else _coconut_match_data_fields(_coconut_case_match_to_5, Yield, 'Yield', 2)  #152 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #152 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_16[0]  #152 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_16[1]  #152 (line in Coconut source)
                _coconut_case_match_check_5 = True  #152 (line in Coconut source)
        if _coconut_case_match_check_5:  #152 (line in Coconut source)
            y = _coconut_match_set_name_y  #152 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #152 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #152 (line in Coconut source)
            try:  #153 (line in Coconut source)
                _coconut_tre_check_0 = foldlT is _coconut_recursive_func_2  #153 (line in Coconut source)
            except _coconut.NameError:  #153 (line in Coconut source)
                _coconut_tre_check_0 = False  #153 (line in Coconut source)
            if _coconut_tre_check_0:  #153 (line in Coconut source)
                (func, x, m,) = (func, func(x, y), rest,)  #153 (line in Coconut source)
                continue  #153 (line in Coconut source)
            else:  #153 (line in Coconut source)
                return _coconut_tail_call_of(foldlT)(func, func(x, y), rest)  #153 (line in Coconut source)

        if _coconut_case_match_check_5 is False:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #154 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_sentinel  #154 (line in Coconut source)
                otherwise = _coconut_sentinel  #154 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Await):  #154 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is Await and _coconut.len(_coconut_case_match_to_5) == 3 else _coconut_match_data_fields(_coconut_case_match_to_5, Await, 'Await', 3)  #154 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #154 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_17[2]  #154 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #154 (line in Coconut source)
            if _coconut_case_match_check_5:  #154 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #154 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #154 (line in Coconut source)
                try:  #155 (line in Coconut source)
                    _coconut_tre_check_0 = foldlT is _coconut_recursive_func_2  #155 (line in Coconut source)
                except _coconut.NameError:  #155 (line in Coconut source)
                    _coconut_tre_check_0 = False  #155 (line in Coconut source)
                if _coconut_tre_check_0:  #155 (line in Coconut source)
                    (func, x, m,) = (func, x, otherwise,)  #155 (line in Coconut source)
                    continue  #155 (line in Coconut source)
                else:  #155 (line in Coconut source)
                    return _coconut_tail_call_of(foldlT)(func, x, otherwise)  #155 (line in Coconut source)

        if _coconut_case_match_check_5 is False:  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #156 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_sentinel  #156 (line in Coconut source)
                get = _coconut_sentinel  #156 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Later):  #156 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is Later and _coconut.len(_coconut_case_match_to_5) == 1 else _coconut_match_data_fields(_coconut_case_match_to_5, Later, 'Later', 1)  #156 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #156 (line in Coconut source)
                    _coconut_match_set_name_get = _coconut_match_temp_18[0]  #156 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #156 (line in Coconut source)
            if _coconut_case_match_check_5:  #156 (line in Coconut source)
                get = _coconut_match_set_name_get  #156 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #156 (line in Coconut source)
                try:  #157 (line in Coconut source)
                    _coconut_tre_check_0 = foldlT is _coconut_recursive_func_2  #157 (line in Coconut source)
                except _coconut.NameError:  #157 (line in Coconut source)
                    _coconut_tre_check_0 = False  #157 (line in Coconut source)
                if _coconut_tre_check_0:  #157 (line in Coconut source)
                    (func, x, m,) = (func, x, get(),)  #157 (line in Coconut source)
                    continue  #157 (line in Coconut source)
                else:  #157 (line in Coconut source)
                    return _coconut_tail_call_of(foldlT)(func, x, get())  #157 (line in Coconut source)

        if _coconut_case_match_check_5 is False:  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #158 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #158 (line in Coconut source)
                inner = _coconut_sentinel  #158 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Acting):  #158 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is Acting and _coconut.len(_coconut_case_match_to_5) == 1 else _coconut_match_data_fields(_coconut_case_match_to_5, Acting, 'Acting', 1)  #158 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #158 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19[0]  #158 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, _PurePlaceholder):  #158 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, _PurePlaceholder, '_PurePlaceholder', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #158 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_21[0]  #158 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #158 (line in Coconut source)
            if _coconut_case_match_check_5:  #158 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #158 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #158 (line in Coconut source)
                try:  #159 (line in Coconut source)
                    _coconut_tre_check_0 = foldlT is _coconut_recursive_func_2  #159 (line in Coconut source)
                except _coconut.NameError:  #159 (line in Coconut source)
                    _coconut_tre_check_0 = False  #159 (line in Coconut source)
                if _coconut_tre_check_0:  #159 (line in Coconut source)
                    (func, x, m,) = (func, x, inner,)  #159 (line in Coconut source)
                    continue  #159 (line in Coconut source)
                else:  #159 (line in Coconut source)
                    return _coconut_tail_call_of(foldlT)(func, x, inner)  #159 (line in Coconut source)

        if _coconut_case_match_check_5 is False:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #160 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #160 (line in Coconut source)
                action = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Acting):  #160 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is Acting and _coconut.len(_coconut_case_match_to_5) == 1 else _coconut_match_data_fields(_coconut_case_match_to_5, Acting, 'Acting', 1)  #160 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #160 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_22[0]  #160 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #160 (line in Coconut source)
            if _coconut_case_match_check_5:  #160 (line in Coconut source)
                action = _coconut_match_set_name_action  #160 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #160 (line in Coconut source)
                return _coconut_tail_call_of((bind))(action, _coconut_partial(foldlT, func, x))  #161 (line in Coconut source)
        if _coconut_case_match_check_5 is False:  #162 (line in Coconut source)
            return _coconut_tail_call_of(pure)(x)  #163 (line in Coconut source)
        return None  #145 (line in Coconut source)

_coconut_recursive_func_2 = foldlT  #145 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlT)  #145 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def runT_(m: _M) -> T.Any:  #166 (line in Coconut source)
    """
    runT_ :: Monad m => MachineT m k b -> m ()
    -- runs a machine without any input, for its effects
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(foldlT)((lambda _, _y: ()), (), m)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runT_)  #166 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def runT(m: _M) -> T.Any:  #174 (line in Coconut source)
    """
    runT :: Monad m => MachineT m k b -> m [b]
    -- runs a machine without any input, and gives all of its outputs
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_in_order, foldlT((lambda xs, x: (x, xs)), (), m))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runT)  #174 (line in Coconut source)


def _in_order(xs: T.Any) -> T.List[T.Any]:  #182 (line in Coconut source)
    """The elements of a linked list, from the last to the first."""  #183 (line in Coconut source)
    return [x for x, _ in takewhile(bool, iterate(_coconut.operator.itemgetter((1)), xs))][::-1]  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #182 (line in Coconut source)


_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #187 (line in Coconut source)

def run(m: MachineT[T.Any, _coconut_typevar_O_3]) -> T.List[_coconut_typevar_O_3]:  #187 (line in Coconut source)
    """
    run :: MachineT Identity k b -> [b]
    -- the outputs of a machine without any effects. For only some of them (of an
    --  infinite one, for example), use it as a Foldable: take(5, m)
    """  #192 (line in Coconut source)
    return list(m.__toList__())  #193 (line in Coconut source)


# Making machines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #187 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #199 (line in Coconut source)
_coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #199 (line in Coconut source)

def encased(step: MachineT[_coconut_typevar_K_3, _coconut_typevar_O_4]) -> MachineT[_coconut_typevar_K_3, _coconut_typevar_O_4]:  #199 (line in Coconut source)
    """
    encased :: Monad m => Step k o (MachineT m k o) -> MachineT m k o
    -- (a step is a machine already here)
    """  #203 (line in Coconut source)
    return step  #204 (line in Coconut source)


#: stopped :: Machine k b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(encased)  #199 (line in Coconut source)


stopped: MachineT[T.Any, T.Any] = Stop()  #208 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #208 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def stepMachine(m: _M, func: _coconut.typing.Callable[[_M], _M]) -> _M:  #211 (line in Coconut source)
    """
    stepMachine :: Monad m => MachineT m k o -> (Step k o (MachineT m k o) -> MachineT m k' o') -> MachineT m k' o'
    -- func of the machine's Stop, Yield, or Await, for making one machine out of
    --  another
    """  #216 (line in Coconut source)
    _coconut_case_match_to_6 = force(m)  #217 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #218 (line in Coconut source)
    if TYPE_CHECKING:  #218 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #218 (line in Coconut source)
        _coconut_match_set_name_action = _coconut_sentinel  #218 (line in Coconut source)
        action = _coconut_sentinel  #218 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Acting):  #218 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_case_match_to_6 if _coconut_type(_coconut_case_match_to_6) is Acting and _coconut.len(_coconut_case_match_to_6) == 1 else _coconut_match_data_fields(_coconut_case_match_to_6, Acting, 'Acting', 1)  #218 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #218 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_match_temp_23[0]  #218 (line in Coconut source)
            _coconut_case_match_check_6 = True  #218 (line in Coconut source)
    if _coconut_case_match_check_6:  #218 (line in Coconut source)
        action = _coconut_match_set_name_action  #218 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #218 (line in Coconut source)
        return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(stepMachine, {1: func}, 2, ()))  #219 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #220 (line in Coconut source)
        if TYPE_CHECKING:  #220 (line in Coconut source)
            step = _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #220 (line in Coconut source)
            try: assert not _coconut.isinstance(_coconut_case_match_to_6, Acting)  #220 (line in Coconut source)
            finally: pass  #220 (line in Coconut source)
        step = _coconut_case_match_to_6  #220 (line in Coconut source)
        return _coconut_tail_call_of(func)(step)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepMachine)  #211 (line in Coconut source)


def pass_(request: T.Any) -> MachineT[T.Any, T.Any]:  #224 (line in Coconut source)
    """
    pass :: k o -> Machine k o
    -- gives everything that it gets by asking for this
    """  #228 (line in Coconut source)
    return Await(lambda x: Yield(x, Later(lambda: pass_(request))), request, stopped)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pass_)  #224 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def starve(m: _M, after: _M) -> _M:  #232 (line in Coconut source)
    """
    starve :: Monad m => MachineT m k0 b -> MachineT m k b -> MachineT m k b
    -- m, without any input, and then the other one
    """  #236 (line in Coconut source)
    _coconut_case_match_to_7 = force(m)  #237 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #238 (line in Coconut source)
    if TYPE_CHECKING:  #238 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #238 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #238 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #238 (line in Coconut source)
        x = _coconut_sentinel  #238 (line in Coconut source)
        rest = _coconut_sentinel  #238 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Yield):  #238 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is Yield and _coconut.len(_coconut_case_match_to_7) == 2 else _coconut_match_data_fields(_coconut_case_match_to_7, Yield, 'Yield', 2)  #238 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #238 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_24[0]  #238 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_24[1]  #238 (line in Coconut source)
            _coconut_case_match_check_7 = True  #238 (line in Coconut source)
    if _coconut_case_match_check_7:  #238 (line in Coconut source)
        x = _coconut_match_set_name_x  #238 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #238 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #238 (line in Coconut source)
        return Yield(x, Later(lambda: starve(rest, after)))  #239 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #240 (line in Coconut source)
        if TYPE_CHECKING:  #240 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #240 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_sentinel  #240 (line in Coconut source)
            otherwise = _coconut_sentinel  #240 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Await):  #240 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is Await and _coconut.len(_coconut_case_match_to_7) == 3 else _coconut_match_data_fields(_coconut_case_match_to_7, Await, 'Await', 3)  #240 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #240 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_25[2]  #240 (line in Coconut source)
                _coconut_case_match_check_7 = True  #240 (line in Coconut source)
        if _coconut_case_match_check_7:  #240 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #240 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #240 (line in Coconut source)
            return _coconut_tail_call_of(starve)(otherwise, after)  #241 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #242 (line in Coconut source)
        if TYPE_CHECKING:  #242 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #242 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #242 (line in Coconut source)
            action = _coconut_sentinel  #242 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Acting):  #242 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is Acting and _coconut.len(_coconut_case_match_to_7) == 1 else _coconut_match_data_fields(_coconut_case_match_to_7, Acting, 'Acting', 1)  #242 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #242 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_26[0]  #242 (line in Coconut source)
                _coconut_case_match_check_7 = True  #242 (line in Coconut source)
        if _coconut_case_match_check_7:  #242 (line in Coconut source)
            action = _coconut_match_set_name_action  #242 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #242 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(starve, {1: after}, 2, ()))  #243 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #244 (line in Coconut source)
        return after  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(starve)  #232 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def fit(func: _coconut.typing.Callable[[T.Any], T.Any], m: _M) -> _M:  #248 (line in Coconut source)
    """
    fit :: Monad m => (forall a. k a -> k' a) -> MachineT m k o -> MachineT m k' o
    -- changes what a machine asks for
    """  #252 (line in Coconut source)
    _coconut_case_match_to_8 = m  #253 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #254 (line in Coconut source)
    if TYPE_CHECKING:  #254 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #254 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #254 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #254 (line in Coconut source)
        x = _coconut_sentinel  #254 (line in Coconut source)
        rest = _coconut_sentinel  #254 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, Yield):  #254 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_case_match_to_8 if _coconut_type(_coconut_case_match_to_8) is Yield and _coconut.len(_coconut_case_match_to_8) == 2 else _coconut_match_data_fields(_coconut_case_match_to_8, Yield, 'Yield', 2)  #254 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #254 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_27[0]  #254 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_27[1]  #254 (line in Coconut source)
            _coconut_case_match_check_8 = True  #254 (line in Coconut source)
    if _coconut_case_match_check_8:  #254 (line in Coconut source)
        x = _coconut_match_set_name_x  #254 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #254 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #254 (line in Coconut source)
        return Yield(x, Later(lambda: fit(func, rest)))  #255 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #256 (line in Coconut source)
        if TYPE_CHECKING:  #256 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #256 (line in Coconut source)
            _coconut_match_set_name_use = _coconut_sentinel  #256 (line in Coconut source)
            _coconut_match_set_name_request = _coconut_sentinel  #256 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_sentinel  #256 (line in Coconut source)
            use = _coconut_sentinel  #256 (line in Coconut source)
            request = _coconut_sentinel  #256 (line in Coconut source)
            otherwise = _coconut_sentinel  #256 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Await):  #256 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_case_match_to_8 if _coconut_type(_coconut_case_match_to_8) is Await and _coconut.len(_coconut_case_match_to_8) == 3 else _coconut_match_data_fields(_coconut_case_match_to_8, Await, 'Await', 3)  #256 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #256 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_28[0]  #256 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_28[1]  #256 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_28[2]  #256 (line in Coconut source)
                _coconut_case_match_check_8 = True  #256 (line in Coconut source)
        if _coconut_case_match_check_8:  #256 (line in Coconut source)
            use = _coconut_match_set_name_use  #256 (line in Coconut source)
            request = _coconut_match_set_name_request  #256 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #256 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #256 (line in Coconut source)
            return Await(lambda x: fit(func, use(x)), func(request), Later(lambda: fit(func, otherwise)))  #257 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #258 (line in Coconut source)
        if TYPE_CHECKING:  #258 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #258 (line in Coconut source)
            _coconut_match_set_name_get = _coconut_sentinel  #258 (line in Coconut source)
            get = _coconut_sentinel  #258 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Later):  #258 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_8 if _coconut_type(_coconut_case_match_to_8) is Later and _coconut.len(_coconut_case_match_to_8) == 1 else _coconut_match_data_fields(_coconut_case_match_to_8, Later, 'Later', 1)  #258 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #258 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_29[0]  #258 (line in Coconut source)
                _coconut_case_match_check_8 = True  #258 (line in Coconut source)
        if _coconut_case_match_check_8:  #258 (line in Coconut source)
            get = _coconut_match_set_name_get  #258 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #258 (line in Coconut source)
            return Later(lambda: fit(func, get()))  #259 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #260 (line in Coconut source)
        if TYPE_CHECKING:  #260 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #260 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #260 (line in Coconut source)
            action = _coconut_sentinel  #260 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Acting):  #260 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_8 if _coconut_type(_coconut_case_match_to_8) is Acting and _coconut.len(_coconut_case_match_to_8) == 1 else _coconut_match_data_fields(_coconut_case_match_to_8, Acting, 'Acting', 1)  #260 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #260 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_30[0]  #260 (line in Coconut source)
                _coconut_case_match_check_8 = True  #260 (line in Coconut source)
        if _coconut_case_match_check_8:  #260 (line in Coconut source)
            action = _coconut_match_set_name_action  #260 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #260 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_partial(fit, func))  #261 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #262 (line in Coconut source)
        if TYPE_CHECKING:  #262 (line in Coconut source)
            try: assert not _coconut.isinstance(m, (Yield, Await, Later, Acting))  #262 (line in Coconut source)
            finally: pass  #262 (line in Coconut source)
        return m  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fit)  #248 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def fitM(nat: _coconut.typing.Callable[[T.Any], T.Any], m: _M) -> _M:  #266 (line in Coconut source)
    """
    fitM :: (Monad m, Monad m') => (forall a. m a -> m' a) -> MachineT m k o -> MachineT m' k o
    -- changes the monad that a machine is in
    """  #270 (line in Coconut source)
    _coconut_case_match_to_9 = m  #271 (line in Coconut source)
    _coconut_case_match_check_9 = False  # type: _coconut.bool  #272 (line in Coconut source)
    if TYPE_CHECKING:  #272 (line in Coconut source)
        _coconut_case_match_to_9_orig = _coconut_case_match_to_9  #272 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #272 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #272 (line in Coconut source)
        x = _coconut_sentinel  #272 (line in Coconut source)
        rest = _coconut_sentinel  #272 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_9, Yield):  #272 (line in Coconut source)
        _coconut_match_temp_31 = _coconut_case_match_to_9 if _coconut_type(_coconut_case_match_to_9) is Yield and _coconut.len(_coconut_case_match_to_9) == 2 else _coconut_match_data_fields(_coconut_case_match_to_9, Yield, 'Yield', 2)  #272 (line in Coconut source)
        if _coconut_match_temp_31 is not None:  #272 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_31[0]  #272 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_31[1]  #272 (line in Coconut source)
            _coconut_case_match_check_9 = True  #272 (line in Coconut source)
    if _coconut_case_match_check_9:  #272 (line in Coconut source)
        x = _coconut_match_set_name_x  #272 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #272 (line in Coconut source)
    if _coconut_case_match_check_9 is True:  #272 (line in Coconut source)
        return Yield(x, Later(lambda: fitM(nat, rest)))  #273 (line in Coconut source)
    if _coconut_case_match_check_9 is False:  #274 (line in Coconut source)
        if TYPE_CHECKING:  #274 (line in Coconut source)
            _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #274 (line in Coconut source)
            _coconut_match_set_name_use = _coconut_sentinel  #274 (line in Coconut source)
            _coconut_match_set_name_request = _coconut_sentinel  #274 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_sentinel  #274 (line in Coconut source)
            use = _coconut_sentinel  #274 (line in Coconut source)
            request = _coconut_sentinel  #274 (line in Coconut source)
            otherwise = _coconut_sentinel  #274 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_9, Await):  #274 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_case_match_to_9 if _coconut_type(_coconut_case_match_to_9) is Await and _coconut.len(_coconut_case_match_to_9) == 3 else _coconut_match_data_fields(_coconut_case_match_to_9, Await, 'Await', 3)  #274 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #274 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_32[0]  #274 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_32[1]  #274 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_32[2]  #274 (line in Coconut source)
                _coconut_case_match_check_9 = True  #274 (line in Coconut source)
        if _coconut_case_match_check_9:  #274 (line in Coconut source)
            use = _coconut_match_set_name_use  #274 (line in Coconut source)
            request = _coconut_match_set_name_request  #274 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #274 (line in Coconut source)
        if _coconut_case_match_check_9 is True:  #274 (line in Coconut source)
            return Await(lambda x: fitM(nat, use(x)), request, Later(lambda: fitM(nat, otherwise)))  #275 (line in Coconut source)
    if _coconut_case_match_check_9 is False:  #276 (line in Coconut source)
        if TYPE_CHECKING:  #276 (line in Coconut source)
            _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #276 (line in Coconut source)
            _coconut_match_set_name_get = _coconut_sentinel  #276 (line in Coconut source)
            get = _coconut_sentinel  #276 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_9, Later):  #276 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_case_match_to_9 if _coconut_type(_coconut_case_match_to_9) is Later and _coconut.len(_coconut_case_match_to_9) == 1 else _coconut_match_data_fields(_coconut_case_match_to_9, Later, 'Later', 1)  #276 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #276 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_33[0]  #276 (line in Coconut source)
                _coconut_case_match_check_9 = True  #276 (line in Coconut source)
        if _coconut_case_match_check_9:  #276 (line in Coconut source)
            get = _coconut_match_set_name_get  #276 (line in Coconut source)
        if _coconut_case_match_check_9 is True:  #276 (line in Coconut source)
            return Later(lambda: fitM(nat, get()))  #277 (line in Coconut source)
    if _coconut_case_match_check_9 is False:  #278 (line in Coconut source)
        if TYPE_CHECKING:  #278 (line in Coconut source)
            _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #278 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #278 (line in Coconut source)
            action = _coconut_sentinel  #278 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_9, Acting):  #278 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_case_match_to_9 if _coconut_type(_coconut_case_match_to_9) is Acting and _coconut.len(_coconut_case_match_to_9) == 1 else _coconut_match_data_fields(_coconut_case_match_to_9, Acting, 'Acting', 1)  #278 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #278 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_34[0]  #278 (line in Coconut source)
                _coconut_case_match_check_9 = True  #278 (line in Coconut source)
        if _coconut_case_match_check_9:  #278 (line in Coconut source)
            action = _coconut_match_set_name_action  #278 (line in Coconut source)
        if _coconut_case_match_check_9 is True:  #278 (line in Coconut source)
            return _coconut_tail_call_of(acting)(nat(action), _coconut_partial(fitM, nat))  #279 (line in Coconut source)
    if _coconut_case_match_check_9 is False:  #280 (line in Coconut source)
        if TYPE_CHECKING:  #280 (line in Coconut source)
            try: assert not _coconut.isinstance(m, (Yield, Await, Later, Acting))  #280 (line in Coconut source)
            finally: pass  #280 (line in Coconut source)
        return m  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fitM)  #266 (line in Coconut source)


_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_O_5 = _coconut.typing.TypeVar("_coconut_typevar_O_5", infer_variance=True)  #284 (line in Coconut source)

@_coconut_tco  #284 (line in Coconut source)
def tagDone(done: _coconut.typing.Callable[[_coconut_typevar_O_5], bool], m: MachineT[_coconut_typevar_K_4, _coconut_typevar_O_5]) -> MachineT[_coconut_typevar_K_4, Either[_coconut_typevar_O_5, _coconut_typevar_O_5]]:  #284 (line in Coconut source)
    """
    tagDone :: Monad m => (o -> Bool) -> MachineT m k o -> MachineT m k (Either o o)
    -- a Left for each output that done holds for, for deconstruct
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(_map)((lambda x: Left(x) if done(x) else Right(x)), m)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagDone)  #284 (line in Coconut source)


_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #292 (line in Coconut source)
_coconut_typevar_O_6 = _coconut.typing.TypeVar("_coconut_typevar_O_6", infer_variance=True)  #292 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #292 (line in Coconut source)

@_coconut_tco  #292 (line in Coconut source)
def finishWith(func: _coconut.typing.Callable[[_coconut_typevar_O_6], Maybe[_coconut_typevar_R_0]], m: MachineT[_coconut_typevar_K_5, _coconut_typevar_O_6]) -> MachineT[_coconut_typevar_K_5, Either[_coconut_typevar_R_0, _coconut_typevar_O_6]]:  #292 (line in Coconut source)
    """
    finishWith :: Monad m => (o -> Maybe r) -> MachineT m k o -> MachineT m k (Either r o)
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(_map)((lambda x: maybe(Right(x), Left, func(x))), m)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finishWith)  #292 (line in Coconut source)


__all__ = [  #299 (line in Coconut source)
    "MachineT",  #300 (line in Coconut source)
    "force",  #301 (line in Coconut source)
    "acting",  #302 (line in Coconut source)
    "runMachineT",  #303 (line in Coconut source)
    "runMachine",  #304 (line in Coconut source)
    "foldlT",  #305 (line in Coconut source)
    "runT_",  #306 (line in Coconut source)
    "runT",  #307 (line in Coconut source)
    "run",  #308 (line in Coconut source)
    "encased",  #309 (line in Coconut source)
    "stopped",  #310 (line in Coconut source)
    "stepMachine",  #311 (line in Coconut source)
    "pass_",  #312 (line in Coconut source)
    "starve",  #313 (line in Coconut source)
    "fit",  #314 (line in Coconut source)
    "fitM",  #315 (line in Coconut source)
    "tagDone",  #316 (line in Coconut source)
    "finishWith",  #317 (line in Coconut source)
    "Machine",  #318 (line in Coconut source)
    "Stop",  #319 (line in Coconut source)
    "Yield",  #320 (line in Coconut source)
    "Await",  #321 (line in Coconut source)
    "Later",  #322 (line in Coconut source)
    "Acting"]  #323 (line in Coconut source)
