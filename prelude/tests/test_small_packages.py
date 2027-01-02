#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2fe74ab0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_small_packages.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.StateVar, Data.Fix, and Math.NumberTheory.Logarithms.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude import Just  #7 (line in Coconut source)
from prelude import Maybe  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import toList  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #8 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #8 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #8 (line in Coconut source)
from prelude.Data.Fix import Fix  #9 (line in Coconut source)
from prelude.Data.Fix import Mu  #9 (line in Coconut source)
from prelude.Data.Fix import Nu  #9 (line in Coconut source)
from prelude.Data.Fix import foldFix  #9 (line in Coconut source)
from prelude.Data.Fix import foldFixM  #9 (line in Coconut source)
from prelude.Data.Fix import foldMu  #9 (line in Coconut source)
from prelude.Data.Fix import foldNu  #9 (line in Coconut source)
from prelude.Data.Fix import hoistFix  #9 (line in Coconut source)
from prelude.Data.Fix import hoistFix_  #9 (line in Coconut source)
from prelude.Data.Fix import hoistMu  #9 (line in Coconut source)
from prelude.Data.Fix import hoistNu  #9 (line in Coconut source)
from prelude.Data.Fix import refoldM  #9 (line in Coconut source)
from prelude.Data.Fix import unFix  #9 (line in Coconut source)
from prelude.Data.Fix import unfoldFix  #9 (line in Coconut source)
from prelude.Data.Fix import unfoldFixM  #9 (line in Coconut source)
from prelude.Data.Fix import unfoldMu  #9 (line in Coconut source)
from prelude.Data.Fix import unfoldNu  #9 (line in Coconut source)
from prelude.Data.Fix import unwrapFix  #9 (line in Coconut source)
from prelude.Data.Fix import unwrapMu  #9 (line in Coconut source)
from prelude.Data.Fix import unwrapNu  #9 (line in Coconut source)
from prelude.Data.Fix import wrapFix  #9 (line in Coconut source)
from prelude.Data.Fix import wrapMu  #9 (line in Coconut source)
from prelude.Data.Fix import wrapNu  #9 (line in Coconut source)
from prelude.Data.Functor.Contravariant import contramap  #34 (line in Coconut source)
from prelude.Data.IORef import newIORef  #35 (line in Coconut source)
from prelude.Data.IORef import readIORef  #35 (line in Coconut source)
from prelude.Data.StateVar import StateVar  #36 (line in Coconut source)
from prelude.Data.StateVar import get  #36 (line in Coconut source)
from prelude.Data.StateVar import makeGettableStateVar  #36 (line in Coconut source)
from prelude.Data.StateVar import makeSettableStateVar  #36 (line in Coconut source)
from prelude.Data.StateVar import makeStateVar  #36 (line in Coconut source)
from prelude.Data.StateVar import mapStateVar  #36 (line in Coconut source)
from prelude.Data.StateVar import _coconut_op_U24_U3d  #44 (line in Coconut source)
from prelude.Data.StateVar import _coconut_op_U24_U3d_U21  #44 (line in Coconut source)
from prelude.Data.StateVar import _coconut_op_U24_U7e  #44 (line in Coconut source)
from prelude.Data.StateVar import _coconut_op_U24_U7e_U21  #44 (line in Coconut source)
from prelude.Math.NumberTheory.Logarithms import integerLog10  #45 (line in Coconut source)
from prelude.Math.NumberTheory.Logarithms import integerLog2  #45 (line in Coconut source)
from prelude.Math.NumberTheory.Logarithms import integerLogBase  #45 (line in Coconut source)
from prelude.tests.helpers import raised  #50 (line in Coconut source)
from prelude.base.deriving import deriving  #51 (line in Coconut source)
from prelude.base.deriving import Foldable  #51 (line in Coconut source)
from prelude.base.deriving import Functor  #51 (line in Coconut source)
from prelude.base.deriving import Traversable  #51 (line in Coconut source)


def test_variables() -> None:  #54 (line in Coconut source)
    ref = unIO(newIORef(1))  #55 (line in Coconut source)
    var = unIO(atomically(newTVar(1)))  #56 (line in Coconut source)
    unIO((_coconut_op_U24_U3d)(ref, 5))  #57 (line in Coconut source)
    unIO((_coconut_op_U24_U7e)(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #58 (line in Coconut source)
    unIO((_coconut_op_U24_U3d_U21)(var, 10))  #59 (line in Coconut source)
    unIO((_coconut_op_U24_U7e_U21)(var, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))  #60 (line in Coconut source)
    assert ((  #61 (line in Coconut source)
            unIO(get(ref)),  #63 (line in Coconut source)
            unIO(get(var)),  #64 (line in Coconut source)
            unIO(get(readIORef(ref))),  #65 (line in Coconut source)
            unIO(get(readTVar(var))))  #66 (line in Coconut source)
        == (6, 20, 6, 20))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_variables)  #54 (line in Coconut source)


def test_variables_of_your_own() -> None:  #72 (line in Coconut source)
    ref = unIO(newIORef(3))  #73 (line in Coconut source)
    double: StateVar[int] = makeStateVar(  #74 (line in Coconut source)
        readIORef(ref).__fmap__(_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), lambda x: (_coconut_op_U24_U3d)(ref, x // 2))  #75 (line in Coconut source)
    unIO((_coconut_op_U24_U3d)(double, 10))  #77 (line in Coconut source)
    assert (unIO(get(ref)), unIO(get(double))) == (5, 10)  #78 (line in Coconut source)
    unIO((_coconut_op_U24_U7e)(double, (_coconut_complex_partial(_coconut.operator.add, {1: 2}, 2, ()))))  #79 (line in Coconut source)
    assert unIO(get(ref)) == 6  #80 (line in Coconut source)
    text = mapStateVar(int, str, double)  #81 (line in Coconut source)
    unIO((_coconut_op_U24_U3d)(text, "20"))  #82 (line in Coconut source)
    assert (unIO(get(text)), unIO(get(ref))) == ("20", 10)  #83 (line in Coconut source)
    unIO((_coconut_op_U24_U3d)(contramap(len, makeSettableStateVar(lambda n: (_coconut_op_U24_U3d)(ref, n))), "four"))  #84 (line in Coconut source)
    assert unIO(get(makeGettableStateVar(readIORef(ref)))) == 4  #85 (line in Coconut source)
    assert ((_coconut.isinstance)(  #86 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: get(T.cast(T.Any, 3)))), TypeError)  #87 (line in Coconut source)
        and (_coconut.isinstance)(raised(_coconut_implicit_lambda(lambda _=None: (_coconut_op_U24_U3d)(3, 4))), TypeError))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_variables_of_your_own)  #72 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #93 (line in Coconut source)
if TYPE_CHECKING:  #93 (line in Coconut source)
    class _coconut_data_fields_Lit(_coconut.typing.Tuple['int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #93 (line in Coconut source)
        __match_args__ = ('n',)  #93 (line in Coconut source)
        def __new__(cls, n: 'int') -> 'Lit[_coconut.typing.Any]':  #93 (line in Coconut source)
            raise _coconut.NotImplementedError()  #93 (line in Coconut source)
        @_coconut.property  #93 (line in Coconut source)
        def n(self) -> 'int':  #93 (line in Coconut source)
            raise _coconut.NotImplementedError()  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    class _coconut_data_fields_Lit(_coconut.NamedTuple("Lit", [("n", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #93 (line in Coconut source)
        __slots__ = ()  #93 (line in Coconut source)
@deriving(Functor, Foldable, Traversable)  #92 (line in Coconut source)
class Lit(_coconut_data_fields_Lit[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('n',)  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        n: int  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #93 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #97 (line in Coconut source)
if TYPE_CHECKING:  #97 (line in Coconut source)
    class _coconut_data_fields_Add(_coconut.typing.Tuple['_coconut_typevar_A_1', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #97 (line in Coconut source)
        __match_args__ = ('x', 'y')  #97 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_1', y: '_coconut_typevar_A_1'):  #97 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_1':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def y(self) -> '_coconut_typevar_A_1':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    class _coconut_data_fields_Add(_coconut.NamedTuple("Add", [("x", '_coconut_typevar_A_1'), ("y", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #97 (line in Coconut source)
        __slots__ = ()  #97 (line in Coconut source)
@deriving(Functor, Foldable, Traversable)  #96 (line in Coconut source)
class Add(_coconut_data_fields_Add[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('x', 'y')  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        x: _coconut_typevar_A_1  #97 (line in Coconut source)
        y: _coconut_typevar_A_1  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #97 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #101 (line in Coconut source)
if TYPE_CHECKING:  #101 (line in Coconut source)
    class _coconut_data_fields_Mul(_coconut.typing.Tuple['_coconut_typevar_A_2', '_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #101 (line in Coconut source)
        __match_args__ = ('x', 'y')  #101 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_2', y: '_coconut_typevar_A_2'):  #101 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #101 (line in Coconut source)
        @_coconut.property  #101 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_2':  #101 (line in Coconut source)
            raise _coconut.NotImplementedError()  #101 (line in Coconut source)
        @_coconut.property  #101 (line in Coconut source)
        def y(self) -> '_coconut_typevar_A_2':  #101 (line in Coconut source)
            raise _coconut.NotImplementedError()  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    class _coconut_data_fields_Mul(_coconut.NamedTuple("Mul", [("x", '_coconut_typevar_A_2'), ("y", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #101 (line in Coconut source)
        __slots__ = ()  #101 (line in Coconut source)
@deriving(Functor, Foldable, Traversable)  #100 (line in Coconut source)
class Mul(_coconut_data_fields_Mul[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('x', 'y')  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        x: _coconut_typevar_A_2  #101 (line in Coconut source)
        y: _coconut_typevar_A_2  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #101 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    def value(layer: T.Any) -> int:  #104 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #104 (line in Coconut source)
            if _coconut.isinstance(layer, Lit) or _coconut.isinstance(layer, Add) or _coconut.isinstance(layer, Mul):  #104 (line in Coconut source)
                pass  #104 (line in Coconut source)
            else:  #104 (line in Coconut source)
                _coconut.match_must_be_total(layer)  #104 (line in Coconut source)
        if _coconut.isinstance(layer, Lit):  #106 (line in Coconut source)
            n = layer.n  #106 (line in Coconut source)
            return n  #106 (line in Coconut source)
        if _coconut.isinstance(layer, Add):  #107 (line in Coconut source)
            _coconut_case_x_0 = layer.x  #107 (line in Coconut source)
            _coconut_case_y_0 = layer.y  #107 (line in Coconut source)
            return _coconut_case_x_0 + _coconut_case_y_0  #107 (line in Coconut source)
        if _coconut.isinstance(layer, Mul):  #108 (line in Coconut source)
            _coconut_case_x_1 = layer.x  #108 (line in Coconut source)
            _coconut_case_y_1 = layer.y  #108 (line in Coconut source)
            return _coconut_case_x_1 * _coconut_case_y_1  #108 (line in Coconut source)


        raise _coconut.NotImplementedError  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    @_coconut_match_params('1 layer', {"layer": 'T.Any', "return": 'int'})  #104 (line in Coconut source)
    def value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        if not _coconut_match_check_0:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Lit if TYPE_CHECKING or _coconut_type(Lit) is _coconut_type else _coconut_checkable(Lit)):  #106 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Lit, 'Lit', 1)  #106 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                n = _coconut_match_set_name_n  #106 (line in Coconut source)

                return n  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Add if TYPE_CHECKING or _coconut_type(Add) is _coconut_type else _coconut_checkable(Add)):  #107 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Add, 'Add', 2)  #107 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #107 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #107 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[1]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                x = _coconut_match_set_name_x  #107 (line in Coconut source)
                y = _coconut_match_set_name_y  #107 (line in Coconut source)

                return x + y  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Mul if TYPE_CHECKING or _coconut_type(Mul) is _coconut_type else _coconut_checkable(Mul)):  #108 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Mul, 'Mul', 2)  #108 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #108 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_5[1]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                x = _coconut_match_set_name_x  #108 (line in Coconut source)
                y = _coconut_match_set_name_y  #108 (line in Coconut source)

                return x * y  #108 (line in Coconut source)



        if _coconut_match_check_0 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def value', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def multiplying(layer: T.Any) -> T.Any:  #111 (line in Coconut source)

        if _coconut.isinstance(layer, Add):  #113 (line in Coconut source)
            x = layer.x  #113 (line in Coconut source)
            y = layer.y  #113 (line in Coconut source)
            return Mul(x, y)  #113 (line in Coconut source)
        return layer  #114 (line in Coconut source)


else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('0 layer', {"layer": 'T.Any', "return": 'T.Any'})  #111 (line in Coconut source)
    def multiplying(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        if not _coconut_match_check_1:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Add if TYPE_CHECKING or _coconut_type(Add) is _coconut_type else _coconut_checkable(Add)):  #113 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, Add, 'Add', 2)  #113 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #113 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_7[1]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_1 = True  #113 (line in Coconut source)
            if _coconut_match_check_1:  #113 (line in Coconut source)
                x = _coconut_match_set_name_x  #113 (line in Coconut source)
                y = _coconut_match_set_name_y  #113 (line in Coconut source)

                return _coconut_tail_call_of(Mul)(x, y)  #113 (line in Coconut source)

        if not _coconut_match_check_1:  #114 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("layer" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("layer")  #114 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_8  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_1 = True  #114 (line in Coconut source)
            if _coconut_match_check_1:  #114 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #114 (line in Coconut source)

                return layer  #114 (line in Coconut source)



        if _coconut_match_check_1 is False:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def multiplying', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)




@_coconut_tco  #117 (line in Coconut source)
def halves(n: int) -> T.Any:  #117 (line in Coconut source)
    if n < 2:  #117 (line in Coconut source)
        return _coconut_tail_call_of(Lit)(n)  #117 (line in Coconut source)
    return _coconut_tail_call_of(Add)(n // 2, n - n // 2)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(halves)  #117 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def three() -> Fix:  #120 (line in Coconut source)
    return _coconut_tail_call_of(Fix)(Add(Fix(Lit(1)), Fix(Lit(2))))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(three)  #120 (line in Coconut source)


def test_fix() -> None:  #123 (line in Coconut source)
    assert (  #124 (line in Coconut source)
        foldFix(value, three()) == 3  #125 (line in Coconut source)
        and unwrapFix(three()) == unFix(three())  #126 (line in Coconut source)
        and wrapFix(Lit(1)) == Fix(Lit(1)))  #127 (line in Coconut source)
    assert foldFix(value, unfoldFix(halves, 1000)) == 1000  #129 (line in Coconut source)
    assert (  #130 (line in Coconut source)
        foldFix(value, hoistFix(multiplying, three()))  #131 (line in Coconut source)
        == 2  #132 (line in Coconut source)
        == foldFix(value, hoistFix_(multiplying, three())))  #133 (line in Coconut source)
    deep = unfoldFix(  #135 (line in Coconut source)
        lambda n: Lit(0) if n == 0 else Add(n - 1, n - 1) if n < 3 else Mul(n - 1, 1), 5000)  #136 (line in Coconut source)
    assert foldFix(lambda layer: 1 + max([0, *toList(layer)]), deep) == 5001  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fix)  #123 (line in Coconut source)


def test_fix_with_effects() -> None:  #141 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def positive(layer: T.Any) -> Maybe[int]:  #142 (line in Coconut source)
        if value(layer) > 0:  #143 (line in Coconut source)
            return _coconut_tail_call_of(Just)(value(layer))  #143 (line in Coconut source)
        return nothing  #143 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(positive, None, lambda: {"T": lambda: T, "Maybe": lambda: Maybe, "int": lambda: int})  #142 (line in Coconut source)


    assert (  #146 (line in Coconut source)
        foldFixM(positive, three()) == Just(3)  #147 (line in Coconut source)
        and foldFixM(positive, Fix(Add(Fix(Lit(0)), Fix(Lit(2))))) == nothing)  #148 (line in Coconut source)
    assert (  #150 (line in Coconut source)
        unfoldFixM(lambda n: Just(halves(n)), 3) == Just(unfoldFix(halves, 3))  #151 (line in Coconut source)
        and refoldM(positive, lambda n: Just(halves(n)), 7) == Just(7))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fix_with_effects)  #141 (line in Coconut source)


def test_mu_and_nu() -> None:  #156 (line in Coconut source)
    mu, nu = unfoldMu(halves, 5), unfoldNu(halves, 5)  #157 (line in Coconut source)
    assert foldMu(value, mu) == 5 == foldNu(value, nu)  #158 (line in Coconut source)
    assert (  #159 (line in Coconut source)
        foldMu(value, hoistMu(multiplying, mu))  #160 (line in Coconut source)
        == 1  #161 (line in Coconut source)
        == foldNu(value, hoistNu(multiplying, nu)))  #162 (line in Coconut source)
    assert (  #164 (line in Coconut source)
        wrapMu(unwrapMu(mu)) == mu  #165 (line in Coconut source)
        and wrapNu(unwrapNu(nu)) == nu  #166 (line in Coconut source)
        and mu != unfoldMu(halves, 6)  #167 (line in Coconut source)
        and hash(mu) == hash(unfoldMu(halves, 5)))  #168 (line in Coconut source)
    assert foldMu(value, wrapMu(Add(mu, mu))) == 10 == foldNu(value, wrapNu(Add(nu, nu)))  #170 (line in Coconut source)
    assert (  #171 (line in Coconut source)
        repr(unfoldMu(halves, 1)) == f"unfoldMu(unFix, {Fix(Lit(1))!r})"  #172 (line in Coconut source)
        and (isinstance)(mu, Mu) and  #173 (line in Coconut source)
        (isinstance)(nu, Nu))  #174 (line in Coconut source)
    # a Nu can go on forever:
    forever = unfoldNu(lambda n: Add(n + 1, n), 0)  #177 (line in Coconut source)
    assert unwrapNu(unwrapNu(forever).x).x.seed == 2  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mu_and_nu)  #156 (line in Coconut source)


def test_logarithms() -> None:  #181 (line in Coconut source)
    bases = [2, 3, 7, 10, 1000]  #182 (line in Coconut source)
    assert all(  #183 (line in Coconut source)
        (integerLogBase(b, b**k + d) == (k - 1 if d < 0 else k)  #184 (line in Coconut source)
        for b in bases for k in (1, 2, 5, 64, 301) for d in (-1, 0, 1)))  #185 (line in Coconut source)
    assert (  #187 (line in Coconut source)
        [integerLog2(n) for n in (1, 2, 1023, 1024)] == [0, 1, 9, 10]  #188 (line in Coconut source)
        and integerLog10(10**5000) == 5000)  #189 (line in Coconut source)
    assert None not in [  #191 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: integerLogBase(2, 0))),  #192 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: integerLogBase(1, 5))),  #193 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: integerLog2(0)))]  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logarithms)  #181 (line in Coconut source)
