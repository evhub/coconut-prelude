#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x26782de2

# Compiled with Coconut version 3.4.0-post_dev144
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



if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #24 (line in Coconut source)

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
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_type_first_MachineT(_coconut.type_first['MachineT']): pass  # pyright: ignore[reportMissingTypeArgument]  #31 (line in Coconut source)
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
    def __mappend__(self: _coconut.typing.Union[Stop[_coconut_typevar_K_0, _coconut_typevar_O_0], Yield[_coconut_typevar_K_0, _coconut_typevar_O_0], Await[_coconut_typevar_K_0, _coconut_typevar_O_0], Later[_coconut_typevar_K_0, _coconut_typevar_O_0], Acting[_coconut_typevar_K_0, _coconut_typevar_O_0]], other: MachineT[_coconut_typevar_K_0, _coconut_typevar_P_1]) -> MachineT[_coconut_typevar_K_0, _coconut.Union[_coconut_typevar_O_0, _coconut_typevar_P_1]]:  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
        return _coconut_tail_call_of(_after)(self, other)  #48 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    def __mempty__() -> MachineT[T.Any, T.Any]:  #51 (line in Coconut source)
        return Stop()  #51 (line in Coconut source)


    def __toList__(self: _coconut.typing.Union[Stop[_coconut_typevar_K_0, _coconut_typevar_O_0], Yield[_coconut_typevar_K_0, _coconut_typevar_O_0], Await[_coconut_typevar_K_0, _coconut_typevar_O_0], Later[_coconut_typevar_K_0, _coconut_typevar_O_0], Acting[_coconut_typevar_K_0, _coconut_typevar_O_0]]) -> T.Iterator[_coconut_typevar_O_0]:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
        return iter(unfold(_next_output, self))  #53 (line in Coconut source)


    def __bool__(self: _coconut.typing.Union[Stop[_coconut_typevar_K_0, _coconut_typevar_O_0], Yield[_coconut_typevar_K_0, _coconut_typevar_O_0], Await[_coconut_typevar_K_0, _coconut_typevar_O_0], Later[_coconut_typevar_K_0, _coconut_typevar_O_0], Acting[_coconut_typevar_K_0, _coconut_typevar_O_0]]) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
        return True  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __hoist__(self: _coconut.typing.Union[Stop[_coconut_typevar_K_0, _coconut_typevar_O_0], Yield[_coconut_typevar_K_0, _coconut_typevar_O_0], Await[_coconut_typevar_K_0, _coconut_typevar_O_0], Later[_coconut_typevar_K_0, _coconut_typevar_O_0], Acting[_coconut_typevar_K_0, _coconut_typevar_O_0]], nat: _coconut.typing.Callable[[T.Any], T.Any]) -> MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]:  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
        return _coconut_tail_call_of(fitM)(nat, self)  #57 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[Stop[_coconut_typevar_K_0, _coconut_typevar_O_0], Yield[_coconut_typevar_K_0, _coconut_typevar_O_0], Await[_coconut_typevar_K_0, _coconut_typevar_O_0], Later[_coconut_typevar_K_0, _coconut_typevar_O_0], Acting[_coconut_typevar_K_0, _coconut_typevar_O_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
        return "<MachineT>"  #59 (line in Coconut source)


    #: type Machine k o = forall m. Monad m => MachineT m k o

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #31 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_MachineT = _coconut.class_named(_coconut_py_str('MachineT'))(_coconut_union_MachineT)  #31 (line in Coconut source)
class Stop(_coconut_union_MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0], _coconut.collections.namedtuple("Stop", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_tuple_Yield(_coconut.typing.Tuple['_coconut_typevar_O_0', 'MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #37 (line in Coconut source)
        pass  #37 (line in Coconut source)
    class _coconut_data_fields_Yield(_coconut_type_first_MachineT, _coconut_data_tuple_Yield[_coconut_typevar_K_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #37 (line in Coconut source)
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
    class _coconut_data_fields_Yield(_coconut.NamedTuple("Yield", [("output", '_coconut_typevar_O_0'), ("rest", 'MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #37 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        output: _coconut_typevar_O_0  #37 (line in Coconut source)
        rest: MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (output, rest,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('output', 'rest'))  #37 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    class _coconut_data_tuple_Await(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]', 'T.Any', 'MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #38 (line in Coconut source)
        pass  #38 (line in Coconut source)
    class _coconut_data_fields_Await(_coconut_type_first_MachineT, _coconut_data_tuple_Await[_coconut_typevar_K_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #38 (line in Coconut source)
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
    class _coconut_data_fields_Await(_coconut.NamedTuple("Await", [("func", '_coconut.typing.Callable[[T.Any], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]'), ("request", 'T.Any'), ("otherwise", 'MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #38 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]  #38 (line in Coconut source)
        request: T.Any  #38 (line in Coconut source)
        otherwise: MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, request, otherwise,) = _coconut.data_field_getters(3)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'request', 'otherwise'))  #38 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_tuple_Later(_coconut.typing.Tuple['_coconut.typing.Callable[[], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #39 (line in Coconut source)
        pass  #39 (line in Coconut source)
    class _coconut_data_fields_Later(_coconut_type_first_MachineT, _coconut_data_tuple_Later[_coconut_typevar_K_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #39 (line in Coconut source)
        __match_args__ = ('get',)  #39 (line in Coconut source)
        def __new__(cls, get: '_coconut.typing.Callable[[], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def get(self) -> '_coconut.typing.Callable[[], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_Later(_coconut.NamedTuple("Later", [("get", '_coconut.typing.Callable[[], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #39 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        get: _coconut.typing.Callable[[], MachineT[_coconut_typevar_K_0, _coconut_typevar_O_0]]  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (get,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('get',))  #39 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_tuple_Acting(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #40 (line in Coconut source)
        pass  #40 (line in Coconut source)
    class _coconut_data_fields_Acting(_coconut_type_first_MachineT, _coconut_data_tuple_Acting[_coconut_typevar_K_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #40 (line in Coconut source)
        __match_args__ = ('action',)  #40 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'Acting[_coconut.typing.Any, _coconut.typing.Any]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def action(self) -> 'T.Any':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_Acting(_coconut.NamedTuple("Acting", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0]):  #40 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        action: T.Any  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #40 (line in Coconut source)

if TYPE_CHECKING:  #31 (line in Coconut source)
    _coconut_never_type_MachineT: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Yield[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_Await[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_Later[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_Acting[_coconut.typing.Any, _coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #31 (line in Coconut source)
    MachineT: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_MachineT, Stop[_coconut_typevar_K_0, _coconut_typevar_O_0], Yield[_coconut_typevar_K_0, _coconut_typevar_O_0], Await[_coconut_typevar_K_0, _coconut_typevar_O_0], Later[_coconut_typevar_K_0, _coconut_typevar_O_0], Acting[_coconut_typevar_K_0, _coconut_typevar_O_0]]  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _coconut_union_MachineT.__union_variants__ = (Stop, Yield, Await, Later, Acting)  #31 (line in Coconut source)
    _coconut_union_MachineT.__union__ = _coconut_union_MachineT  #31 (line in Coconut source)
    MachineT = _coconut_union_MachineT  #31 (line in Coconut source)

_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #63 (line in Coconut source)
if TYPE_CHECKING:  #63 (line in Coconut source)
    Machine = _coconut.TypeAliasType("Machine", 'MachineT[_coconut_typevar_K_1, _coconut_typevar_O_1]', type_params=(_coconut_typevar_K_1, _coconut_typevar_O_1,))  # type: _coconut.typing.TypeAlias  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    Machine = _coconut_type_alias('Machine', 'MachineT[_coconut_typevar_K_1, _coconut_typevar_O_1]', _coconut.globals(), None, None, (_coconut_typevar_K_1, _coconut_typevar_O_1,))  #63 (line in Coconut source)

if TYPE_CHECKING:  #64 (line in Coconut source)
    _M = _coconut.TypeAliasType("_M", 'MachineT[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    _M = _coconut_type_alias('_M', 'MachineT[T.Any, T.Any]', _coconut.globals())  #64 (line in Coconut source)



@_coconut_tco  #67 (line in Coconut source)
def force(m: _M) -> _M:  #67 (line in Coconut source)
    """What a machine is, once it's needed: anything but a Later."""  #68 (line in Coconut source)
    while True:  #67 (line in Coconut source)
        _coconut_case_match_to_0 = m  #68 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
        if TYPE_CHECKING:  #70 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #70 (line in Coconut source)
            _coconut_match_set_name_get = _coconut.unmatched  #70 (line in Coconut source)
            get = _coconut.unmatched  #70 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Later):  #70 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Later and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Later, 'Later', 1)  #70 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #70 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_0[0]  #70 (line in Coconut source)
                _coconut_case_match_check_0 = True  #70 (line in Coconut source)
        if _coconut_case_match_check_0:  #70 (line in Coconut source)
            get = _coconut_match_set_name_get  #70 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #70 (line in Coconut source)
            try:  #71 (line in Coconut source)
                _coconut_tre_check_0 = force is _coconut_recursive_func_0  #71 (line in Coconut source)
            except _coconut.NameError:  #71 (line in Coconut source)
                _coconut_tre_check_0 = False  #71 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #71 (line in Coconut source)
                (m,) = (get(),)  #71 (line in Coconut source)
                continue  #71 (line in Coconut source)
            else:  #71 (line in Coconut source)
                return _coconut_tail_call_of(force)(get())  #71 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #72 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #72 (line in Coconut source)
                inner = _coconut.unmatched  #72 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Acting):  #72 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Acting and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Acting, 'Acting', 1)  #72 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #72 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1[0]  #72 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, _PurePlaceholder if TYPE_CHECKING or _coconut_type(_PurePlaceholder) is _coconut_type else _coconut_checkable(_PurePlaceholder)):  #72 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, _PurePlaceholder, '_PurePlaceholder', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #72 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_3[0]  #72 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_case_match_check_0:  #72 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #72 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #72 (line in Coconut source)
                try:  #73 (line in Coconut source)
                    _coconut_tre_check_0 = force is _coconut_recursive_func_0  #73 (line in Coconut source)
                except _coconut.NameError:  #73 (line in Coconut source)
                    _coconut_tre_check_0 = False  #73 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #73 (line in Coconut source)
                    (m,) = (inner,)  #73 (line in Coconut source)
                    continue  #73 (line in Coconut source)
                else:  #73 (line in Coconut source)
                    return _coconut_tail_call_of(force)(inner)  #73 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                assert not _coconut.isinstance(m, Later)  #74 (line in Coconut source)
            return m  #75 (line in Coconut source)
        return None  #67 (line in Coconut source)

_coconut_recursive_func_0 = force  #67 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(force)  #67 (line in Coconut source)


def acting(action: T.Any, func: _coconut.typing.Callable[[T.Any], _M]) -> _M:  #78 (line in Coconut source)
    """A machine that's func(m) for the machine m that an action results in."""  #79 (line in Coconut source)
    return Acting(fmap(func, action))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acting)  #78 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _map(func: _coconut.typing.Callable[[T.Any], T.Any], m: _M) -> _M:  #83 (line in Coconut source)
    _coconut_case_match_to_1 = m  #84 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #85 (line in Coconut source)
    if TYPE_CHECKING:  #85 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #85 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #85 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #85 (line in Coconut source)
        x = _coconut.unmatched  #85 (line in Coconut source)
        rest = _coconut.unmatched  #85 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Yield):  #85 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Yield and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, Yield, 'Yield', 2)  #85 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #85 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #85 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_4[1]  #85 (line in Coconut source)
            _coconut_case_match_check_1 = True  #85 (line in Coconut source)
    if _coconut_case_match_check_1:  #85 (line in Coconut source)
        x = _coconut_match_set_name_x  #85 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #85 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #85 (line in Coconut source)
        return Yield(func(x), Later(lambda: _map(func, rest)))  #86 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #87 (line in Coconut source)
        if TYPE_CHECKING:  #87 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #87 (line in Coconut source)
            _coconut_match_set_name_use = _coconut.unmatched  #87 (line in Coconut source)
            _coconut_match_set_name_request = _coconut.unmatched  #87 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut.unmatched  #87 (line in Coconut source)
            use = _coconut.unmatched  #87 (line in Coconut source)
            request = _coconut.unmatched  #87 (line in Coconut source)
            otherwise = _coconut.unmatched  #87 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Await):  #87 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Await and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, Await, 'Await', 3)  #87 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #87 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_5[0]  #87 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_5[1]  #87 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_5[2]  #87 (line in Coconut source)
                _coconut_case_match_check_1 = True  #87 (line in Coconut source)
        if _coconut_case_match_check_1:  #87 (line in Coconut source)
            use = _coconut_match_set_name_use  #87 (line in Coconut source)
            request = _coconut_match_set_name_request  #87 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #87 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #87 (line in Coconut source)
            return Await(  #88 (line in Coconut source)
                lambda x: _map(func, use(x)), request, Later(lambda: _map(func, otherwise)))  #89 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #91 (line in Coconut source)
        if TYPE_CHECKING:  #91 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #91 (line in Coconut source)
            _coconut_match_set_name_get = _coconut.unmatched  #91 (line in Coconut source)
            get = _coconut.unmatched  #91 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Later):  #91 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Later and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Later, 'Later', 1)  #91 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #91 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_6[0]  #91 (line in Coconut source)
                _coconut_case_match_check_1 = True  #91 (line in Coconut source)
        if _coconut_case_match_check_1:  #91 (line in Coconut source)
            get = _coconut_match_set_name_get  #91 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #91 (line in Coconut source)
            return Later(lambda: _map(func, get()))  #92 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #93 (line in Coconut source)
        if TYPE_CHECKING:  #93 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #93 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #93 (line in Coconut source)
            action = _coconut.unmatched  #93 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Acting):  #93 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Acting and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Acting, 'Acting', 1)  #93 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #93 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_7[0]  #93 (line in Coconut source)
                _coconut_case_match_check_1 = True  #93 (line in Coconut source)
        if _coconut_case_match_check_1:  #93 (line in Coconut source)
            action = _coconut_match_set_name_action  #93 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #93 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_partial(_map, func))  #94 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #95 (line in Coconut source)
        if TYPE_CHECKING:  #95 (line in Coconut source)
            assert not _coconut.isinstance(m, (Yield, Await, Later, Acting))  #95 (line in Coconut source)
        return m  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #83 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _after(m: _M, other: _M) -> _M:  #99 (line in Coconut source)
    """m, and then other."""  #100 (line in Coconut source)
    _coconut_case_match_to_2 = m  #101 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #102 (line in Coconut source)
    if TYPE_CHECKING:  #102 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #102 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #102 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #102 (line in Coconut source)
        x = _coconut.unmatched  #102 (line in Coconut source)
        rest = _coconut.unmatched  #102 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Yield):  #102 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Yield and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, Yield, 'Yield', 2)  #102 (line in Coconut source)
        if _coconut_match_temp_8 is not None:  #102 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #102 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_8[1]  #102 (line in Coconut source)
            _coconut_case_match_check_2 = True  #102 (line in Coconut source)
    if _coconut_case_match_check_2:  #102 (line in Coconut source)
        x = _coconut_match_set_name_x  #102 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #102 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #102 (line in Coconut source)
        return Yield(x, Later(lambda: _after(rest, other)))  #103 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #104 (line in Coconut source)
        if TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #104 (line in Coconut source)
            _coconut_match_set_name_use = _coconut.unmatched  #104 (line in Coconut source)
            _coconut_match_set_name_request = _coconut.unmatched  #104 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut.unmatched  #104 (line in Coconut source)
            use = _coconut.unmatched  #104 (line in Coconut source)
            request = _coconut.unmatched  #104 (line in Coconut source)
            otherwise = _coconut.unmatched  #104 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Await):  #104 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Await and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, Await, 'Await', 3)  #104 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #104 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_9[0]  #104 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_9[1]  #104 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_9[2]  #104 (line in Coconut source)
                _coconut_case_match_check_2 = True  #104 (line in Coconut source)
        if _coconut_case_match_check_2:  #104 (line in Coconut source)
            use = _coconut_match_set_name_use  #104 (line in Coconut source)
            request = _coconut_match_set_name_request  #104 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #104 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #104 (line in Coconut source)
            return Await(  #105 (line in Coconut source)
                lambda x: _after(use(x), other),  #106 (line in Coconut source)
                request,  #107 (line in Coconut source)
                Later(lambda: _after(otherwise, other)))  #108 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #110 (line in Coconut source)
        if TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #110 (line in Coconut source)
            _coconut_match_set_name_get = _coconut.unmatched  #110 (line in Coconut source)
            get = _coconut.unmatched  #110 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Later):  #110 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Later and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Later, 'Later', 1)  #110 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #110 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_10[0]  #110 (line in Coconut source)
                _coconut_case_match_check_2 = True  #110 (line in Coconut source)
        if _coconut_case_match_check_2:  #110 (line in Coconut source)
            get = _coconut_match_set_name_get  #110 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #110 (line in Coconut source)
            return Later(lambda: _after(get(), other))  #111 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #112 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #112 (line in Coconut source)
            action = _coconut.unmatched  #112 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Acting):  #112 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Acting and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Acting, 'Acting', 1)  #112 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #112 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_11[0]  #112 (line in Coconut source)
                _coconut_case_match_check_2 = True  #112 (line in Coconut source)
        if _coconut_case_match_check_2:  #112 (line in Coconut source)
            action = _coconut_match_set_name_action  #112 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #112 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(_after, {1: other}, 2, ()))  #113 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #114 (line in Coconut source)
        return other  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #99 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _next_output(m: _M) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _M])]:  #118 (line in Coconut source)
    """The next output of a machine without any effects or inputs, and the rest of it."""  #119 (line in Coconut source)
    while True:  #118 (line in Coconut source)
        _coconut_case_match_to_3 = force(m)  #119 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #121 (line in Coconut source)
        if TYPE_CHECKING:  #121 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #121 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #121 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #121 (line in Coconut source)
            x = _coconut.unmatched  #121 (line in Coconut source)
            rest = _coconut.unmatched  #121 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Yield):  #121 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is Yield and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, Yield, 'Yield', 2)  #121 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #121 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12[0]  #121 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_12[1]  #121 (line in Coconut source)
                _coconut_case_match_check_3 = True  #121 (line in Coconut source)
        if _coconut_case_match_check_3:  #121 (line in Coconut source)
            x = _coconut_match_set_name_x  #121 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #121 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #121 (line in Coconut source)
            return (x, rest)  #122 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #123 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut.unmatched  #123 (line in Coconut source)
                otherwise = _coconut.unmatched  #123 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Await):  #123 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is Await and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, Await, 'Await', 3)  #123 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #123 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_13[2]  #123 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #123 (line in Coconut source)
            if _coconut_case_match_check_3:  #123 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #123 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #123 (line in Coconut source)
                try:  #124 (line in Coconut source)
                    _coconut_tre_check_0 = _next_output is _coconut_recursive_func_1  #124 (line in Coconut source)
                except _coconut.NameError:  #124 (line in Coconut source)
                    _coconut_tre_check_0 = False  #124 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #124 (line in Coconut source)
                    (m,) = (otherwise,)  #124 (line in Coconut source)
                    continue  #124 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    return _coconut_tail_call_of(_next_output)(otherwise)  #124 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #125 (line in Coconut source)
                _coconut_match_set_name_action = _coconut.unmatched  #125 (line in Coconut source)
                action = _coconut.unmatched  #125 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Acting):  #125 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is Acting and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, Acting, 'Acting', 1)  #125 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #125 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_14[0]  #125 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #125 (line in Coconut source)
            if _coconut_case_match_check_3:  #125 (line in Coconut source)
                action = _coconut_match_set_name_action  #125 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #125 (line in Coconut source)
                try:  #126 (line in Coconut source)
                    _coconut_tre_check_0 = _next_output is _coconut_recursive_func_1  #126 (line in Coconut source)
                except _coconut.NameError:  #126 (line in Coconut source)
                    _coconut_tre_check_0 = False  #126 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #126 (line in Coconut source)
                    (m,) = (runIdentity((asTypeOf)(action, Identity(None))),)  #126 (line in Coconut source)
                    continue  #126 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    return _coconut_tail_call_of(_next_output)(runIdentity((asTypeOf)(action, Identity(None))))  #126 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #127 (line in Coconut source)
            return None  #128 (line in Coconut source)
        return None  #118 (line in Coconut source)




_coconut_recursive_func_1 = _next_output  #118 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_output)  #118 (line in Coconut source)


# Running machines:
@_coconut_tco  #134 (line in Coconut source)
def runMachineT(m: _M) -> T.Any:  #134 (line in Coconut source)
    """
    runMachineT :: MachineT m k o -> m (Step k o (MachineT m k o))
    -- an action that gives a Stop, a Yield, or an Await
    """  #138 (line in Coconut source)
    _coconut_case_match_to_4 = force(m)  #139 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #140 (line in Coconut source)
    if TYPE_CHECKING:  #140 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #140 (line in Coconut source)
        _coconut_match_set_name_action = _coconut.unmatched  #140 (line in Coconut source)
        action = _coconut.unmatched  #140 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Acting):  #140 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is Acting and _coconut.len(_coconut_case_match_to_4) == 1 else _coconut_match_data_fields(_coconut_case_match_to_4, Acting, 'Acting', 1)  #140 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #140 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_match_temp_15[0]  #140 (line in Coconut source)
            _coconut_case_match_check_4 = True  #140 (line in Coconut source)
    if _coconut_case_match_check_4:  #140 (line in Coconut source)
        action = _coconut_match_set_name_action  #140 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #140 (line in Coconut source)
        return _coconut_tail_call_of((bind))(action, runMachineT)  #141 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #142 (line in Coconut source)
        if TYPE_CHECKING:  #142 (line in Coconut source)
            step = _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #142 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_4, Acting)  #142 (line in Coconut source)
        step = _coconut_case_match_to_4  #142 (line in Coconut source)
        return _coconut_tail_call_of(pure)(step)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMachineT)  #134 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #146 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def runMachine(m: MachineT[_coconut_typevar_K_2, _coconut_typevar_O_2]) -> MachineT[_coconut_typevar_K_2, _coconut_typevar_O_2]:  #146 (line in Coconut source)
    """
    runMachine :: MachineT Identity k o -> Step k o (MachineT Identity k o)
    -- a Stop, a Yield, or an Await, for a machine that hasn't got any effects
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)((asTypeOf)(runMachineT(m), Identity(None)))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMachine)  #146 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def foldlT(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, m: _M) -> T.Any:  #154 (line in Coconut source)
    """
    foldlT :: Monad m => (b -> o -> b) -> b -> MachineT m k o -> m b
    -- a machine's outputs, put together from the left. (It's run without any
    --  input, as all of these do.)
    """  #159 (line in Coconut source)
    while True:  #154 (line in Coconut source)
        _coconut_case_match_to_5 = m  #159 (line in Coconut source)
        _coconut_case_match_check_5 = False  # type: _coconut.bool  #161 (line in Coconut source)
        if TYPE_CHECKING:  #161 (line in Coconut source)
            _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #161 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #161 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #161 (line in Coconut source)
            y = _coconut.unmatched  #161 (line in Coconut source)
            rest = _coconut.unmatched  #161 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Yield):  #161 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is Yield and _coconut.len(_coconut_case_match_to_5) == 2 else _coconut_match_data_fields(_coconut_case_match_to_5, Yield, 'Yield', 2)  #161 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #161 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_16[0]  #161 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_16[1]  #161 (line in Coconut source)
                _coconut_case_match_check_5 = True  #161 (line in Coconut source)
        if _coconut_case_match_check_5:  #161 (line in Coconut source)
            y = _coconut_match_set_name_y  #161 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #161 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #161 (line in Coconut source)
            try:  #162 (line in Coconut source)
                _coconut_tre_check_0 = foldlT is _coconut_recursive_func_2  #162 (line in Coconut source)
            except _coconut.NameError:  #162 (line in Coconut source)
                _coconut_tre_check_0 = False  #162 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #162 (line in Coconut source)
                (func, x, m,) = (func, func(x, y), rest,)  #162 (line in Coconut source)
                continue  #162 (line in Coconut source)
            else:  #162 (line in Coconut source)
                return _coconut_tail_call_of(foldlT)(func, func(x, y), rest)  #162 (line in Coconut source)

        if _coconut_case_match_check_5 is False:  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #163 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut.unmatched  #163 (line in Coconut source)
                otherwise = _coconut.unmatched  #163 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Await):  #163 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is Await and _coconut.len(_coconut_case_match_to_5) == 3 else _coconut_match_data_fields(_coconut_case_match_to_5, Await, 'Await', 3)  #163 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #163 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_17[2]  #163 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #163 (line in Coconut source)
            if _coconut_case_match_check_5:  #163 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #163 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #163 (line in Coconut source)
                try:  #164 (line in Coconut source)
                    _coconut_tre_check_0 = foldlT is _coconut_recursive_func_2  #164 (line in Coconut source)
                except _coconut.NameError:  #164 (line in Coconut source)
                    _coconut_tre_check_0 = False  #164 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #164 (line in Coconut source)
                    (func, x, m,) = (func, x, otherwise,)  #164 (line in Coconut source)
                    continue  #164 (line in Coconut source)
                else:  #164 (line in Coconut source)
                    return _coconut_tail_call_of(foldlT)(func, x, otherwise)  #164 (line in Coconut source)

        if _coconut_case_match_check_5 is False:  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #165 (line in Coconut source)
                _coconut_match_set_name_get = _coconut.unmatched  #165 (line in Coconut source)
                get = _coconut.unmatched  #165 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Later):  #165 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is Later and _coconut.len(_coconut_case_match_to_5) == 1 else _coconut_match_data_fields(_coconut_case_match_to_5, Later, 'Later', 1)  #165 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #165 (line in Coconut source)
                    _coconut_match_set_name_get = _coconut_match_temp_18[0]  #165 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #165 (line in Coconut source)
            if _coconut_case_match_check_5:  #165 (line in Coconut source)
                get = _coconut_match_set_name_get  #165 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #165 (line in Coconut source)
                try:  #166 (line in Coconut source)
                    _coconut_tre_check_0 = foldlT is _coconut_recursive_func_2  #166 (line in Coconut source)
                except _coconut.NameError:  #166 (line in Coconut source)
                    _coconut_tre_check_0 = False  #166 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #166 (line in Coconut source)
                    (func, x, m,) = (func, x, get(),)  #166 (line in Coconut source)
                    continue  #166 (line in Coconut source)
                else:  #166 (line in Coconut source)
                    return _coconut_tail_call_of(foldlT)(func, x, get())  #166 (line in Coconut source)

        if _coconut_case_match_check_5 is False:  #167 (line in Coconut source)
            if not TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_5, Acting)  #167 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #167 (line in Coconut source)
                if TYPE_CHECKING:  #167 (line in Coconut source)
                    _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #167 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut.unmatched  #167 (line in Coconut source)
                    inner = _coconut.unmatched  #167 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, Acting)):  #167 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is Acting and _coconut.len(_coconut_case_match_to_5) == 1 else _coconut_match_data_fields(_coconut_case_match_to_5, Acting, 'Acting', 1)  #167 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #167 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19[0]  #167 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_20, _PurePlaceholder if TYPE_CHECKING or _coconut_type(_PurePlaceholder) is _coconut_type else _coconut_checkable(_PurePlaceholder)):  #167 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, _PurePlaceholder, '_PurePlaceholder', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #167 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_21[0]  #167 (line in Coconut source)
                                _coconut_case_match_check_5 = True  #167 (line in Coconut source)
                if _coconut_case_match_check_5:  #167 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #167 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #167 (line in Coconut source)
                try:  #168 (line in Coconut source)
                    _coconut_tre_check_0 = foldlT is _coconut_recursive_func_2  #168 (line in Coconut source)
                except _coconut.NameError:  #168 (line in Coconut source)
                    _coconut_tre_check_0 = False  #168 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #168 (line in Coconut source)
                    (func, x, m,) = (func, x, inner,)  #168 (line in Coconut source)
                    continue  #168 (line in Coconut source)
                else:  #168 (line in Coconut source)
                    return _coconut_tail_call_of(foldlT)(func, x, inner)  #168 (line in Coconut source)

        if _coconut_case_match_check_5 is False:  #169 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #169 (line in Coconut source)
                if TYPE_CHECKING:  #169 (line in Coconut source)
                    _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #169 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut.unmatched  #169 (line in Coconut source)
                    action = _coconut.unmatched  #169 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, Acting)):  #169 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is Acting and _coconut.len(_coconut_case_match_to_5) == 1 else _coconut_match_data_fields(_coconut_case_match_to_5, Acting, 'Acting', 1)  #169 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #169 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_22[0]  #169 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #169 (line in Coconut source)
                if _coconut_case_match_check_5:  #169 (line in Coconut source)
                    action = _coconut_match_set_name_action  #169 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #169 (line in Coconut source)
                return _coconut_tail_call_of((bind))(action, _coconut_partial(foldlT, func, x))  #170 (line in Coconut source)
        if _coconut_case_match_check_5 is False:  #171 (line in Coconut source)
            return _coconut_tail_call_of(pure)(x)  #172 (line in Coconut source)
        return None  #154 (line in Coconut source)

_coconut_recursive_func_2 = foldlT  #154 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlT)  #154 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def runT_(m: _M) -> T.Any:  #175 (line in Coconut source)
    """
    runT_ :: Monad m => MachineT m k b -> m ()
    -- runs a machine without any input, for its effects
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(foldlT)((lambda _, _y: ()), (), m)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runT_)  #175 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def runT(m: _M) -> T.Any:  #183 (line in Coconut source)
    """
    runT :: Monad m => MachineT m k b -> m [b]
    -- runs a machine without any input, and gives all of its outputs
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_in_order, foldlT((lambda xs, x: (x, xs)), (), m))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runT)  #183 (line in Coconut source)


def _in_order(xs: T.Any) -> T.List[T.Any]:  #191 (line in Coconut source)
    """The elements of a linked list, from the last to the first."""  #192 (line in Coconut source)
    return [x for x, _ in takewhile(bool, iterate(_coconut.operator.itemgetter((1)), xs))][::-1]  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #191 (line in Coconut source)


_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #196 (line in Coconut source)

def run(m: MachineT[T.Any, _coconut_typevar_O_3]) -> T.List[_coconut_typevar_O_3]:  #196 (line in Coconut source)
    """
    run :: MachineT Identity k b -> [b]
    -- the outputs of a machine without any effects. For only some of them (of an
    --  infinite one, for example), use it as a Foldable: take(5, m)
    """  #201 (line in Coconut source)
    return list(m.__toList__())  #202 (line in Coconut source)


# Making machines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #196 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #208 (line in Coconut source)
_coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #208 (line in Coconut source)

def encased(step: MachineT[_coconut_typevar_K_3, _coconut_typevar_O_4]) -> MachineT[_coconut_typevar_K_3, _coconut_typevar_O_4]:  #208 (line in Coconut source)
    """
    encased :: Monad m => Step k o (MachineT m k o) -> MachineT m k o
    -- (a step is a machine already here)
    """  #212 (line in Coconut source)
    return step  #213 (line in Coconut source)


#: stopped :: Machine k b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(encased)  #208 (line in Coconut source)


stopped: MachineT[T.Any, T.Any] = Stop()  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #217 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def stepMachine(m: _M, func: _coconut.typing.Callable[[_M], _M]) -> _M:  #220 (line in Coconut source)
    """
    stepMachine :: Monad m => MachineT m k o -> (Step k o (MachineT m k o) -> MachineT m k' o') -> MachineT m k' o'
    -- func of the machine's Stop, Yield, or Await, for making one machine out of
    --  another
    """  #225 (line in Coconut source)
    _coconut_case_match_to_6 = force(m)  #226 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #227 (line in Coconut source)
    if TYPE_CHECKING:  #227 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #227 (line in Coconut source)
        _coconut_match_set_name_action = _coconut.unmatched  #227 (line in Coconut source)
        action = _coconut.unmatched  #227 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Acting):  #227 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_case_match_to_6 if _coconut_type(_coconut_case_match_to_6) is Acting and _coconut.len(_coconut_case_match_to_6) == 1 else _coconut_match_data_fields(_coconut_case_match_to_6, Acting, 'Acting', 1)  #227 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #227 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_match_temp_23[0]  #227 (line in Coconut source)
            _coconut_case_match_check_6 = True  #227 (line in Coconut source)
    if _coconut_case_match_check_6:  #227 (line in Coconut source)
        action = _coconut_match_set_name_action  #227 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #227 (line in Coconut source)
        return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(stepMachine, {1: func}, 2, ()))  #228 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #229 (line in Coconut source)
        if TYPE_CHECKING:  #229 (line in Coconut source)
            step = _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #229 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_6, Acting)  #229 (line in Coconut source)
        step = _coconut_case_match_to_6  #229 (line in Coconut source)
        return _coconut_tail_call_of(func)(step)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepMachine)  #220 (line in Coconut source)


def pass_(request: T.Any) -> MachineT[T.Any, T.Any]:  #233 (line in Coconut source)
    """
    pass :: k o -> Machine k o
    -- gives everything that it gets by asking for this
    """  #237 (line in Coconut source)
    return Await(lambda x: Yield(x, Later(lambda: pass_(request))), request, stopped)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pass_)  #233 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def starve(m: _M, after: _M) -> _M:  #241 (line in Coconut source)
    """
    starve :: Monad m => MachineT m k0 b -> MachineT m k b -> MachineT m k b
    -- m, without any input, and then the other one
    """  #245 (line in Coconut source)
    _coconut_case_match_to_7 = force(m)  #246 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #247 (line in Coconut source)
    if TYPE_CHECKING:  #247 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #247 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #247 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #247 (line in Coconut source)
        x = _coconut.unmatched  #247 (line in Coconut source)
        rest = _coconut.unmatched  #247 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Yield):  #247 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is Yield and _coconut.len(_coconut_case_match_to_7) == 2 else _coconut_match_data_fields(_coconut_case_match_to_7, Yield, 'Yield', 2)  #247 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #247 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_24[0]  #247 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_24[1]  #247 (line in Coconut source)
            _coconut_case_match_check_7 = True  #247 (line in Coconut source)
    if _coconut_case_match_check_7:  #247 (line in Coconut source)
        x = _coconut_match_set_name_x  #247 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #247 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #247 (line in Coconut source)
        return Yield(x, Later(lambda: starve(rest, after)))  #248 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #249 (line in Coconut source)
        if TYPE_CHECKING:  #249 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #249 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut.unmatched  #249 (line in Coconut source)
            otherwise = _coconut.unmatched  #249 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Await):  #249 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is Await and _coconut.len(_coconut_case_match_to_7) == 3 else _coconut_match_data_fields(_coconut_case_match_to_7, Await, 'Await', 3)  #249 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #249 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_25[2]  #249 (line in Coconut source)
                _coconut_case_match_check_7 = True  #249 (line in Coconut source)
        if _coconut_case_match_check_7:  #249 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #249 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #249 (line in Coconut source)
            return _coconut_tail_call_of(starve)(otherwise, after)  #250 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #251 (line in Coconut source)
        if TYPE_CHECKING:  #251 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #251 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #251 (line in Coconut source)
            action = _coconut.unmatched  #251 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Acting):  #251 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is Acting and _coconut.len(_coconut_case_match_to_7) == 1 else _coconut_match_data_fields(_coconut_case_match_to_7, Acting, 'Acting', 1)  #251 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #251 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_26[0]  #251 (line in Coconut source)
                _coconut_case_match_check_7 = True  #251 (line in Coconut source)
        if _coconut_case_match_check_7:  #251 (line in Coconut source)
            action = _coconut_match_set_name_action  #251 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #251 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_complex_partial(starve, {1: after}, 2, ()))  #252 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #253 (line in Coconut source)
        return after  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(starve)  #241 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def fit(func: _coconut.typing.Callable[[T.Any], T.Any], m: _M) -> _M:  #257 (line in Coconut source)
    """
    fit :: Monad m => (forall a. k a -> k' a) -> MachineT m k o -> MachineT m k' o
    -- changes what a machine asks for
    """  #261 (line in Coconut source)
    _coconut_case_match_to_8 = m  #262 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #263 (line in Coconut source)
    if TYPE_CHECKING:  #263 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #263 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #263 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #263 (line in Coconut source)
        x = _coconut.unmatched  #263 (line in Coconut source)
        rest = _coconut.unmatched  #263 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, Yield):  #263 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_case_match_to_8 if _coconut_type(_coconut_case_match_to_8) is Yield and _coconut.len(_coconut_case_match_to_8) == 2 else _coconut_match_data_fields(_coconut_case_match_to_8, Yield, 'Yield', 2)  #263 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #263 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_27[0]  #263 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_27[1]  #263 (line in Coconut source)
            _coconut_case_match_check_8 = True  #263 (line in Coconut source)
    if _coconut_case_match_check_8:  #263 (line in Coconut source)
        x = _coconut_match_set_name_x  #263 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #263 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #263 (line in Coconut source)
        return Yield(x, Later(lambda: fit(func, rest)))  #264 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #265 (line in Coconut source)
        if TYPE_CHECKING:  #265 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #265 (line in Coconut source)
            _coconut_match_set_name_use = _coconut.unmatched  #265 (line in Coconut source)
            _coconut_match_set_name_request = _coconut.unmatched  #265 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut.unmatched  #265 (line in Coconut source)
            use = _coconut.unmatched  #265 (line in Coconut source)
            request = _coconut.unmatched  #265 (line in Coconut source)
            otherwise = _coconut.unmatched  #265 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Await):  #265 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_case_match_to_8 if _coconut_type(_coconut_case_match_to_8) is Await and _coconut.len(_coconut_case_match_to_8) == 3 else _coconut_match_data_fields(_coconut_case_match_to_8, Await, 'Await', 3)  #265 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #265 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_28[0]  #265 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_28[1]  #265 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_28[2]  #265 (line in Coconut source)
                _coconut_case_match_check_8 = True  #265 (line in Coconut source)
        if _coconut_case_match_check_8:  #265 (line in Coconut source)
            use = _coconut_match_set_name_use  #265 (line in Coconut source)
            request = _coconut_match_set_name_request  #265 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #265 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #265 (line in Coconut source)
            return Await(  #266 (line in Coconut source)
                lambda x: fit(func, use(x)), func(request), Later(lambda: fit(func, otherwise)))  #267 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #269 (line in Coconut source)
        if TYPE_CHECKING:  #269 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #269 (line in Coconut source)
            _coconut_match_set_name_get = _coconut.unmatched  #269 (line in Coconut source)
            get = _coconut.unmatched  #269 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Later):  #269 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_8 if _coconut_type(_coconut_case_match_to_8) is Later and _coconut.len(_coconut_case_match_to_8) == 1 else _coconut_match_data_fields(_coconut_case_match_to_8, Later, 'Later', 1)  #269 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #269 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_29[0]  #269 (line in Coconut source)
                _coconut_case_match_check_8 = True  #269 (line in Coconut source)
        if _coconut_case_match_check_8:  #269 (line in Coconut source)
            get = _coconut_match_set_name_get  #269 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #269 (line in Coconut source)
            return Later(lambda: fit(func, get()))  #270 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #271 (line in Coconut source)
        if TYPE_CHECKING:  #271 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #271 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #271 (line in Coconut source)
            action = _coconut.unmatched  #271 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Acting):  #271 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_8 if _coconut_type(_coconut_case_match_to_8) is Acting and _coconut.len(_coconut_case_match_to_8) == 1 else _coconut_match_data_fields(_coconut_case_match_to_8, Acting, 'Acting', 1)  #271 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #271 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_30[0]  #271 (line in Coconut source)
                _coconut_case_match_check_8 = True  #271 (line in Coconut source)
        if _coconut_case_match_check_8:  #271 (line in Coconut source)
            action = _coconut_match_set_name_action  #271 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #271 (line in Coconut source)
            return _coconut_tail_call_of(acting)(action, _coconut_partial(fit, func))  #272 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #273 (line in Coconut source)
        if TYPE_CHECKING:  #273 (line in Coconut source)
            assert not _coconut.isinstance(m, (Yield, Await, Later, Acting))  #273 (line in Coconut source)
        return m  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fit)  #257 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def fitM(nat: _coconut.typing.Callable[[T.Any], T.Any], m: _M) -> _M:  #277 (line in Coconut source)
    """
    fitM :: (Monad m, Monad m') => (forall a. m a -> m' a) -> MachineT m k o -> MachineT m' k o
    -- changes the monad that a machine is in
    """  #281 (line in Coconut source)
    _coconut_case_match_to_9 = m  #282 (line in Coconut source)
    _coconut_case_match_check_9 = False  # type: _coconut.bool  #283 (line in Coconut source)
    if TYPE_CHECKING:  #283 (line in Coconut source)
        _coconut_case_match_to_9_orig = _coconut_case_match_to_9  #283 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #283 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #283 (line in Coconut source)
        x = _coconut.unmatched  #283 (line in Coconut source)
        rest = _coconut.unmatched  #283 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_9, Yield):  #283 (line in Coconut source)
        _coconut_match_temp_31 = _coconut_case_match_to_9 if _coconut_type(_coconut_case_match_to_9) is Yield and _coconut.len(_coconut_case_match_to_9) == 2 else _coconut_match_data_fields(_coconut_case_match_to_9, Yield, 'Yield', 2)  #283 (line in Coconut source)
        if _coconut_match_temp_31 is not None:  #283 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_31[0]  #283 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_31[1]  #283 (line in Coconut source)
            _coconut_case_match_check_9 = True  #283 (line in Coconut source)
    if _coconut_case_match_check_9:  #283 (line in Coconut source)
        x = _coconut_match_set_name_x  #283 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #283 (line in Coconut source)
    if _coconut_case_match_check_9 is True:  #283 (line in Coconut source)
        return Yield(x, Later(lambda: fitM(nat, rest)))  #284 (line in Coconut source)
    if _coconut_case_match_check_9 is False:  #285 (line in Coconut source)
        if TYPE_CHECKING:  #285 (line in Coconut source)
            _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #285 (line in Coconut source)
            _coconut_match_set_name_use = _coconut.unmatched  #285 (line in Coconut source)
            _coconut_match_set_name_request = _coconut.unmatched  #285 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut.unmatched  #285 (line in Coconut source)
            use = _coconut.unmatched  #285 (line in Coconut source)
            request = _coconut.unmatched  #285 (line in Coconut source)
            otherwise = _coconut.unmatched  #285 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_9, Await):  #285 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_case_match_to_9 if _coconut_type(_coconut_case_match_to_9) is Await and _coconut.len(_coconut_case_match_to_9) == 3 else _coconut_match_data_fields(_coconut_case_match_to_9, Await, 'Await', 3)  #285 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #285 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_32[0]  #285 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_32[1]  #285 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_32[2]  #285 (line in Coconut source)
                _coconut_case_match_check_9 = True  #285 (line in Coconut source)
        if _coconut_case_match_check_9:  #285 (line in Coconut source)
            use = _coconut_match_set_name_use  #285 (line in Coconut source)
            request = _coconut_match_set_name_request  #285 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #285 (line in Coconut source)
        if _coconut_case_match_check_9 is True:  #285 (line in Coconut source)
            return Await(  #286 (line in Coconut source)
                lambda x: fitM(nat, use(x)), request, Later(lambda: fitM(nat, otherwise)))  #287 (line in Coconut source)
    if _coconut_case_match_check_9 is False:  #289 (line in Coconut source)
        if TYPE_CHECKING:  #289 (line in Coconut source)
            _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #289 (line in Coconut source)
            _coconut_match_set_name_get = _coconut.unmatched  #289 (line in Coconut source)
            get = _coconut.unmatched  #289 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_9, Later):  #289 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_case_match_to_9 if _coconut_type(_coconut_case_match_to_9) is Later and _coconut.len(_coconut_case_match_to_9) == 1 else _coconut_match_data_fields(_coconut_case_match_to_9, Later, 'Later', 1)  #289 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #289 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_33[0]  #289 (line in Coconut source)
                _coconut_case_match_check_9 = True  #289 (line in Coconut source)
        if _coconut_case_match_check_9:  #289 (line in Coconut source)
            get = _coconut_match_set_name_get  #289 (line in Coconut source)
        if _coconut_case_match_check_9 is True:  #289 (line in Coconut source)
            return Later(lambda: fitM(nat, get()))  #290 (line in Coconut source)
    if _coconut_case_match_check_9 is False:  #291 (line in Coconut source)
        if TYPE_CHECKING:  #291 (line in Coconut source)
            _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #291 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #291 (line in Coconut source)
            action = _coconut.unmatched  #291 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_9, Acting):  #291 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_case_match_to_9 if _coconut_type(_coconut_case_match_to_9) is Acting and _coconut.len(_coconut_case_match_to_9) == 1 else _coconut_match_data_fields(_coconut_case_match_to_9, Acting, 'Acting', 1)  #291 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #291 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_34[0]  #291 (line in Coconut source)
                _coconut_case_match_check_9 = True  #291 (line in Coconut source)
        if _coconut_case_match_check_9:  #291 (line in Coconut source)
            action = _coconut_match_set_name_action  #291 (line in Coconut source)
        if _coconut_case_match_check_9 is True:  #291 (line in Coconut source)
            return _coconut_tail_call_of(acting)(nat(action), _coconut_partial(fitM, nat))  #292 (line in Coconut source)
    if _coconut_case_match_check_9 is False:  #293 (line in Coconut source)
        if TYPE_CHECKING:  #293 (line in Coconut source)
            assert not _coconut.isinstance(m, (Yield, Await, Later, Acting))  #293 (line in Coconut source)
        return m  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fitM)  #277 (line in Coconut source)


_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #297 (line in Coconut source)
_coconut_typevar_O_5 = _coconut.typing.TypeVar("_coconut_typevar_O_5", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #301 (line in Coconut source)
def tagDone(done: _coconut.typing.Callable[[_coconut_typevar_O_5], bool], m: MachineT[_coconut_typevar_K_4, _coconut_typevar_O_5]) -> MachineT[_coconut_typevar_K_4, Either[_coconut_typevar_O_5, _coconut_typevar_O_5]]:  #297 (line in Coconut source)
    """
    tagDone :: Monad m => (o -> Bool) -> MachineT m k o -> MachineT m k (Either o o)
    -- a Left for each output that done holds for, for deconstruct
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(_map)((lambda x: Left(x) if done(x) else Right(x)), m)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagDone)  #297 (line in Coconut source)


_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #305 (line in Coconut source)
_coconut_typevar_O_6 = _coconut.typing.TypeVar("_coconut_typevar_O_6", infer_variance=True)  #305 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #305 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def finishWith(  #305 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_O_6], Maybe[_coconut_typevar_R_0]],  #306 (line in Coconut source)
    m: MachineT[_coconut_typevar_K_5, _coconut_typevar_O_6]  #307 (line in Coconut source)
    ) -> MachineT[_coconut_typevar_K_5, Either[_coconut_typevar_R_0, _coconut_typevar_O_6]]:  #308 (line in Coconut source)
    """
    finishWith :: Monad m => (o -> Maybe r) -> MachineT m k o -> MachineT m k (Either r o)
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(_map)((lambda x: maybe(Right(x), Left, func(x))), m)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finishWith)  #305 (line in Coconut source)


__all__ = [  #315 (line in Coconut source)
    "MachineT",  #316 (line in Coconut source)
    "force",  #317 (line in Coconut source)
    "acting",  #318 (line in Coconut source)
    "runMachineT",  #319 (line in Coconut source)
    "runMachine",  #320 (line in Coconut source)
    "foldlT",  #321 (line in Coconut source)
    "runT_",  #322 (line in Coconut source)
    "runT",  #323 (line in Coconut source)
    "run",  #324 (line in Coconut source)
    "encased",  #325 (line in Coconut source)
    "stopped",  #326 (line in Coconut source)
    "stepMachine",  #327 (line in Coconut source)
    "pass_",  #328 (line in Coconut source)
    "starve",  #329 (line in Coconut source)
    "fit",  #330 (line in Coconut source)
    "fitM",  #331 (line in Coconut source)
    "tagDone",  #332 (line in Coconut source)
    "finishWith",  #333 (line in Coconut source)
    "Machine",  #334 (line in Coconut source)
    "Stop",  #335 (line in Coconut source)
    "Yield",  #336 (line in Coconut source)
    "Await",  #337 (line in Coconut source)
    "Later",  #338 (line in Coconut source)
    "Acting"]  #339 (line in Coconut source)
