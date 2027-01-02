#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9cb46738

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Test/DejaFu/Refinement.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.DejaFu.Refinement: whether one concurrent program can do no more than
another, whatever else is going on.

    def sig(expression: MVar[int] -> IO[T.Any]) -> Sig =
        Sig(
            initialise=maybe$(newEmptyMVar, newMVar),
            observe=(var, _) => tryReadMVar(var),
            interfere=(var, x: Maybe[int]) => tryTakeMVar(var) `seqM` mapM_(tryPutMVar$(var), x),
            expression=expression,
        )

    check(sig(readMVar) `strictlyRefines` sig(var => takeMVar(var) `bind` putMVar$(var)))

A property can also be a function whose annotated parameters it should hold for
all of. Its values and the seeds come from SmallCheck's series.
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



import inspect as _inspect  #19 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

from prelude.base.classes import bind  #22 (line in Coconut source)
from prelude.base.io import IO  #23 (line in Coconut source)
from prelude.base.io import putStrLn  #23 (line in Coconut source)
from prelude.base.io import unIO  #23 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Nothing  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.base.types import either  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #25 (line in Coconut source)
from prelude.Control.Monad import void  #26 (line in Coconut source)
from prelude.Control.Monad.Logic import observeMany  #27 (line in Coconut source)
from prelude.Test.DejaFu.Conc import withSetupAndTeardown  #28 (line in Coconut source)
from prelude.Test.DejaFu.SCT import resultsSet  #29 (line in Coconut source)
from prelude.Test.DejaFu.Settings import defaultMemType  #30 (line in Coconut source)
from prelude.Test.DejaFu.Settings import defaultWay  #30 (line in Coconut source)
from prelude.Test.DejaFu.Types import Condition  #31 (line in Coconut source)
from prelude.Test.DejaFu.Types import sameResult  #31 (line in Coconut source)
from prelude.Test.HUnit import _shown  #32 (line in Coconut source)
from prelude.Test.QuickCheck import _param_types  #33 (line in Coconut source)
from prelude.Test.SmallCheck.Series import runSeries  #34 (line in Coconut source)
from prelude.Test.SmallCheck.Series import series  #34 (line in Coconut source)


# Defining properties:


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #40 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_fields_Sig(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_X_0], IO[_coconut_typevar_S_0]]', '_coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_X_0], IO[_coconut_typevar_O_0]]', '_coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_X_0], IO[T.Any]]', '_coconut.typing.Callable[[_coconut_typevar_S_0], IO[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_O_0, _coconut_typevar_X_0]):  #40 (line in Coconut source)
        __match_args__ = ('initialise', 'observe', 'interfere', 'expression')  #40 (line in Coconut source)
        def __new__(cls,  #40 (line in Coconut source)
            initialise: '_coconut.typing.Callable[[_coconut_typevar_X_0], IO[_coconut_typevar_S_0]]',  #41 (line in Coconut source)
            observe: '_coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_X_0], IO[_coconut_typevar_O_0]]',  #42 (line in Coconut source)
            interfere: '_coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_X_0], IO[T.Any]]',  #43 (line in Coconut source)
            expression: '_coconut.typing.Callable[[_coconut_typevar_S_0], IO[T.Any]]'):  #44 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def initialise(self) -> '_coconut.typing.Callable[[_coconut_typevar_X_0], IO[_coconut_typevar_S_0]]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def observe(self) -> '_coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_X_0], IO[_coconut_typevar_O_0]]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def interfere(self) -> '_coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_X_0], IO[T.Any]]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def expression(self) -> '_coconut.typing.Callable[[_coconut_typevar_S_0], IO[T.Any]]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_Sig(_coconut.NamedTuple("Sig", [("initialise", '_coconut.typing.Callable[[_coconut_typevar_X_0], IO[_coconut_typevar_S_0]]'), ("observe", '_coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_X_0], IO[_coconut_typevar_O_0]]'), ("interfere", '_coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_X_0], IO[T.Any]]'), ("expression", '_coconut.typing.Callable[[_coconut_typevar_S_0], IO[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_O_0, _coconut_typevar_X_0]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
class Sig(_coconut_data_fields_Sig[_coconut_typevar_S_0, _coconut_typevar_O_0, _coconut_typevar_X_0], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_O_0, _coconut_typevar_X_0]):  #40 (line in Coconut source)
    """
    data Sig s o x
    -- a concurrent program to compare with others: how to make its state from a
    --  seed, what can be seen of that when it's over, what another thread does to
    --  it meanwhile, and what the program itself does
    """  #51 (line in Coconut source)


    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('initialise', 'observe', 'interfere', 'expression')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        initialise: _coconut.typing.Callable[[_coconut_typevar_X_0], IO[_coconut_typevar_S_0]]  #40 (line in Coconut source)
        observe: _coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_X_0], IO[_coconut_typevar_O_0]]  #40 (line in Coconut source)
        interfere: _coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_X_0], IO[T.Any]]  #40 (line in Coconut source)
        expression: _coconut.typing.Callable[[_coconut_typevar_S_0], IO[T.Any]]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (initialise, observe, interfere, expression,) = _coconut.data_field_getters(4)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('initialise', 'observe', 'interfere', 'expression'))  #40 (line in Coconut source)

_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #54 (line in Coconut source)
if TYPE_CHECKING:  #54 (line in Coconut source)
    class _coconut_type_first_RefinementProperty(_coconut.type_first['RefinementProperty']): pass  # pyright: ignore[reportMissingTypeArgument]  #54 (line in Coconut source)
class _coconut_union_RefinementProperty(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_O_1, _coconut_typevar_X_1]):  #54 (line in Coconut source)
    """
    data RefinementProperty o x
    """  #57 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    if TYPE_CHECKING:  #54 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_RefinementProperty[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #54 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RefinementProperty[_coconut.typing.Any, _coconut.typing.Any]]]'  #54 (line in Coconut source)
    else:  #54 (line in Coconut source)
        _coconut_union_variants = ('Refines', 'EquivalentTo', 'StrictlyRefines', 'ExpectFailure')  #54 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RefinementProperty = _coconut.class_named(_coconut_py_str('RefinementProperty'))(_coconut_union_RefinementProperty)  #54 (line in Coconut source)
if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_data_tuple_Refines(_coconut.typing.Tuple['Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]', 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_1, _coconut_typevar_X_1]):  #58 (line in Coconut source)
        pass  #58 (line in Coconut source)
    class _coconut_data_fields_Refines(_coconut_type_first_RefinementProperty, _coconut_data_tuple_Refines[_coconut_typevar_O_1, _coconut_typevar_X_1], _coconut.typing.Generic[_coconut_typevar_O_1, _coconut_typevar_X_1]):  #58 (line in Coconut source)
        __match_args__ = ('left', 'right')  #58 (line in Coconut source)
        def __new__(cls, left: 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]', right: 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]'):  #58 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def left(self) -> 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def right(self) -> 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    class _coconut_data_fields_Refines(_coconut.NamedTuple("Refines", [("left", 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]'), ("right", 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]')]), _coconut.typing.Generic[_coconut_typevar_O_1, _coconut_typevar_X_1]):  #58 (line in Coconut source)
        __slots__ = ()  #58 (line in Coconut source)
class Refines(_coconut_union_RefinementProperty[_coconut_typevar_O_1, _coconut_typevar_X_1], _coconut_data_fields_Refines[_coconut_typevar_O_1, _coconut_typevar_X_1], _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('left', 'right')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        left: Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]  #58 (line in Coconut source)
        right: Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #58 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_tuple_EquivalentTo(_coconut.typing.Tuple['Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]', 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_1, _coconut_typevar_X_1]):  #59 (line in Coconut source)
        pass  #59 (line in Coconut source)
    class _coconut_data_fields_EquivalentTo(_coconut_type_first_RefinementProperty, _coconut_data_tuple_EquivalentTo[_coconut_typevar_O_1, _coconut_typevar_X_1], _coconut.typing.Generic[_coconut_typevar_O_1, _coconut_typevar_X_1]):  #59 (line in Coconut source)
        __match_args__ = ('left', 'right')  #59 (line in Coconut source)
        def __new__(cls, left: 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]', right: 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]'):  #59 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def left(self) -> 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def right(self) -> 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields_EquivalentTo(_coconut.NamedTuple("EquivalentTo", [("left", 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]'), ("right", 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]')]), _coconut.typing.Generic[_coconut_typevar_O_1, _coconut_typevar_X_1]):  #59 (line in Coconut source)
        __slots__ = ()  #59 (line in Coconut source)
class EquivalentTo(_coconut_union_RefinementProperty[_coconut_typevar_O_1, _coconut_typevar_X_1], _coconut_data_fields_EquivalentTo[_coconut_typevar_O_1, _coconut_typevar_X_1], _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('left', 'right')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        left: Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]  #59 (line in Coconut source)
        right: Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #59 (line in Coconut source)
if TYPE_CHECKING:  #60 (line in Coconut source)
    class _coconut_data_tuple_StrictlyRefines(_coconut.typing.Tuple['Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]', 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_1, _coconut_typevar_X_1]):  #60 (line in Coconut source)
        pass  #60 (line in Coconut source)
    class _coconut_data_fields_StrictlyRefines(_coconut_type_first_RefinementProperty, _coconut_data_tuple_StrictlyRefines[_coconut_typevar_O_1, _coconut_typevar_X_1], _coconut.typing.Generic[_coconut_typevar_O_1, _coconut_typevar_X_1]):  #60 (line in Coconut source)
        __match_args__ = ('left', 'right')  #60 (line in Coconut source)
        def __new__(cls, left: 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]', right: 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]'):  #60 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def left(self) -> 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def right(self) -> 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    class _coconut_data_fields_StrictlyRefines(_coconut.NamedTuple("StrictlyRefines", [("left", 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]'), ("right", 'Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]')]), _coconut.typing.Generic[_coconut_typevar_O_1, _coconut_typevar_X_1]):  #60 (line in Coconut source)
        __slots__ = ()  #60 (line in Coconut source)
class StrictlyRefines(_coconut_union_RefinementProperty[_coconut_typevar_O_1, _coconut_typevar_X_1], _coconut_data_fields_StrictlyRefines[_coconut_typevar_O_1, _coconut_typevar_X_1], _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('left', 'right')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        left: Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]  #60 (line in Coconut source)
        right: Sig[T.Any, _coconut_typevar_O_1, _coconut_typevar_X_1]  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #60 (line in Coconut source)
if TYPE_CHECKING:  #61 (line in Coconut source)
    class _coconut_data_tuple_ExpectFailure(_coconut.typing.Tuple[_coconut.typing.Union['RefinementProperty[_coconut_typevar_O_1, _coconut_typevar_X_1]', '_coconut_never_type_RefinementProperty']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_1, _coconut_typevar_X_1]):  #61 (line in Coconut source)
        pass  #61 (line in Coconut source)
    class _coconut_data_fields_ExpectFailure(_coconut_type_first_RefinementProperty, _coconut_data_tuple_ExpectFailure[_coconut_typevar_O_1, _coconut_typevar_X_1], _coconut.typing.Generic[_coconut_typevar_O_1, _coconut_typevar_X_1]):  #61 (line in Coconut source)
        __match_args__ = ('prop',)  #61 (line in Coconut source)
        def __new__(cls, prop: 'RefinementProperty[_coconut_typevar_O_1, _coconut_typevar_X_1]'):  #61 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def prop(self) -> 'RefinementProperty[_coconut_typevar_O_1, _coconut_typevar_X_1]':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    class _coconut_data_fields_ExpectFailure(_coconut.NamedTuple("ExpectFailure", [("prop", 'RefinementProperty[_coconut_typevar_O_1, _coconut_typevar_X_1]')]), _coconut.typing.Generic[_coconut_typevar_O_1, _coconut_typevar_X_1]):  #61 (line in Coconut source)
        __slots__ = ()  #61 (line in Coconut source)
class ExpectFailure(_coconut_union_RefinementProperty[_coconut_typevar_O_1, _coconut_typevar_X_1], _coconut_data_fields_ExpectFailure[_coconut_typevar_O_1, _coconut_typevar_X_1], _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('prop',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        prop: RefinementProperty[_coconut_typevar_O_1, _coconut_typevar_X_1]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prop,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prop',))  #61 (line in Coconut source)


if TYPE_CHECKING:  #54 (line in Coconut source)
    _coconut_never_type_RefinementProperty: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Refines[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_EquivalentTo[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_StrictlyRefines[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_ExpectFailure[_coconut.typing.Any, _coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #54 (line in Coconut source)
    RefinementProperty: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_RefinementProperty, Refines[_coconut_typevar_O_1, _coconut_typevar_X_1], EquivalentTo[_coconut_typevar_O_1, _coconut_typevar_X_1], StrictlyRefines[_coconut_typevar_O_1, _coconut_typevar_X_1], ExpectFailure[_coconut_typevar_O_1, _coconut_typevar_X_1]]  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    _coconut_union_RefinementProperty.__union_variants__ = (Refines, EquivalentTo, StrictlyRefines, ExpectFailure)  #54 (line in Coconut source)
    _coconut_union_RefinementProperty.__union__ = _coconut_union_RefinementProperty  #54 (line in Coconut source)
    RefinementProperty = _coconut_union_RefinementProperty  #54 (line in Coconut source)

_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #64 (line in Coconut source)
_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #64 (line in Coconut source)

def refines(  #64 (line in Coconut source)
    left: Sig[T.Any, _coconut_typevar_O_2, _coconut_typevar_X_2],  #65 (line in Coconut source)
    right: Sig[T.Any, _coconut_typevar_O_2, _coconut_typevar_X_2]  #66 (line in Coconut source)
    ) -> RefinementProperty[_coconut_typevar_O_2, _coconut_typevar_X_2]:  #67 (line in Coconut source)
    """
    refines, (=>=) :: Ord o => Sig s1 o x -> Sig s2 o x -> RefinementProperty o x
    -- everything that can be seen of left can be seen of right
    """  #71 (line in Coconut source)
    return Refines(left, right)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refines)  #64 (line in Coconut source)


_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_X_3 = _coconut.typing.TypeVar("_coconut_typevar_X_3", infer_variance=True)  #75 (line in Coconut source)

def strictlyRefines(  #75 (line in Coconut source)
    left: Sig[T.Any, _coconut_typevar_O_3, _coconut_typevar_X_3],  #76 (line in Coconut source)
    right: Sig[T.Any, _coconut_typevar_O_3, _coconut_typevar_X_3]  #77 (line in Coconut source)
    ) -> RefinementProperty[_coconut_typevar_O_3, _coconut_typevar_X_3]:  #78 (line in Coconut source)
    """
    strictlyRefines, (->-) :: Ord o => Sig s1 o x -> Sig s2 o x -> RefinementProperty o x
    -- refines, but the other way around doesn't hold
    """  #82 (line in Coconut source)
    return StrictlyRefines(left, right)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strictlyRefines)  #75 (line in Coconut source)


_coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #86 (line in Coconut source)
_coconut_typevar_X_4 = _coconut.typing.TypeVar("_coconut_typevar_X_4", infer_variance=True)  #86 (line in Coconut source)

def equivalentTo(  #86 (line in Coconut source)
    left: Sig[T.Any, _coconut_typevar_O_4, _coconut_typevar_X_4],  #87 (line in Coconut source)
    right: Sig[T.Any, _coconut_typevar_O_4, _coconut_typevar_X_4]  #88 (line in Coconut source)
    ) -> RefinementProperty[_coconut_typevar_O_4, _coconut_typevar_X_4]:  #89 (line in Coconut source)
    """
    equivalentTo, (===) :: Ord o => Sig s1 o x -> Sig s2 o x -> RefinementProperty o x
    -- what can be seen of both is the same
    """  #93 (line in Coconut source)
    return EquivalentTo(left, right)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(equivalentTo)  #86 (line in Coconut source)


_coconut_typevar_O_5 = _coconut.typing.TypeVar("_coconut_typevar_O_5", infer_variance=True)  #97 (line in Coconut source)
_coconut_typevar_X_5 = _coconut.typing.TypeVar("_coconut_typevar_X_5", infer_variance=True)  #97 (line in Coconut source)

def expectFailure(prop: RefinementProperty[_coconut_typevar_O_5, _coconut_typevar_X_5]) -> RefinementProperty[_coconut_typevar_O_5, _coconut_typevar_X_5]:  #97 (line in Coconut source)
    """
    expectFailure :: RefinementProperty o x -> RefinementProperty o x
    """  #100 (line in Coconut source)
    return ExpectFailure(prop)  #101 (line in Coconut source)


# Testing them:


#: how a program ended (nothing if it was fine), and what could be seen then
if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectFailure)  #97 (line in Coconut source)


if TYPE_CHECKING:  #108 (line in Coconut source)
    _Seen = _coconut.TypeAliasType("_Seen", 'T.List[(_coconut.typing.Tuple[Maybe[Condition], T.Any])]')  # type: _coconut.typing.TypeAlias  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    _Seen = _coconut_type_alias('_Seen', 'T.List[(_coconut.typing.Tuple[Maybe[Condition], T.Any])]', _coconut.globals())  #108 (line in Coconut source)



_coconut_typevar_O_6 = _coconut.typing.TypeVar("_coconut_typevar_O_6", infer_variance=True)  #111 (line in Coconut source)
_coconut_typevar_X_6 = _coconut.typing.TypeVar("_coconut_typevar_X_6", infer_variance=True)  #111 (line in Coconut source)
class _coconut_union_FailedProperty(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_O_6, _coconut_typevar_X_6]):  #111 (line in Coconut source)
    """
    data FailedProperty o x
    -- the seed and arguments for which a property doesn't hold, and what can be
    --  seen of each side
    """  #116 (line in Coconut source)

    __slots__ = ()  #111 (line in Coconut source)
    if TYPE_CHECKING:  #111 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_FailedProperty[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #111 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FailedProperty[_coconut.typing.Any, _coconut.typing.Any]]]'  #111 (line in Coconut source)
    else:  #111 (line in Coconut source)
        _coconut_union_variants = ('CounterExample', 'NoExpectedFailure')  #111 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FailedProperty = _coconut.class_named(_coconut_py_str('FailedProperty'))(_coconut_union_FailedProperty)  #111 (line in Coconut source)
if TYPE_CHECKING:  #118 (line in Coconut source)
    class _coconut_data_fields_CounterExample(_coconut.typing.Tuple['_coconut_typevar_X_6', 'T.List[str]', 'T.List[(_coconut.typing.Tuple[Maybe[Condition], _coconut_typevar_O_6])]', 'T.List[(_coconut.typing.Tuple[Maybe[Condition], _coconut_typevar_O_6])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_6, _coconut_typevar_X_6]):  #118 (line in Coconut source)
        __match_args__ = ('failingSeed', 'failingArgs', 'leftResults', 'rightResults')  #118 (line in Coconut source)
        def __new__(cls,  #118 (line in Coconut source)
            failingSeed: '_coconut_typevar_X_6',  #119 (line in Coconut source)
            failingArgs: 'T.List[str]',  #120 (line in Coconut source)
            leftResults: 'T.List[(_coconut.typing.Tuple[Maybe[Condition], _coconut_typevar_O_6])]',  #121 (line in Coconut source)
            rightResults: 'T.List[(_coconut.typing.Tuple[Maybe[Condition], _coconut_typevar_O_6])]'):  #122 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #118 (line in Coconut source)
        @_coconut.property  #118 (line in Coconut source)
        def failingSeed(self) -> '_coconut_typevar_X_6':  #118 (line in Coconut source)
            raise _coconut.NotImplementedError()  #118 (line in Coconut source)
        @_coconut.property  #118 (line in Coconut source)
        def failingArgs(self) -> 'T.List[str]':  #118 (line in Coconut source)
            raise _coconut.NotImplementedError()  #118 (line in Coconut source)
        @_coconut.property  #118 (line in Coconut source)
        def leftResults(self) -> 'T.List[(_coconut.typing.Tuple[Maybe[Condition], _coconut_typevar_O_6])]':  #118 (line in Coconut source)
            raise _coconut.NotImplementedError()  #118 (line in Coconut source)
        @_coconut.property  #118 (line in Coconut source)
        def rightResults(self) -> 'T.List[(_coconut.typing.Tuple[Maybe[Condition], _coconut_typevar_O_6])]':  #118 (line in Coconut source)
            raise _coconut.NotImplementedError()  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    class _coconut_data_fields_CounterExample(_coconut.NamedTuple("CounterExample", [("failingSeed", '_coconut_typevar_X_6'), ("failingArgs", 'T.List[str]'), ("leftResults", 'T.List[(_coconut.typing.Tuple[Maybe[Condition], _coconut_typevar_O_6])]'), ("rightResults", 'T.List[(_coconut.typing.Tuple[Maybe[Condition], _coconut_typevar_O_6])]')]), _coconut.typing.Generic[_coconut_typevar_O_6, _coconut_typevar_X_6]):  #118 (line in Coconut source)
        __slots__ = ()  #118 (line in Coconut source)
class CounterExample(_coconut_union_FailedProperty[_coconut_typevar_O_6, _coconut_typevar_X_6], _coconut_data_fields_CounterExample[_coconut_typevar_O_6, _coconut_typevar_X_6], _coconut.union_variant):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('failingSeed', 'failingArgs', 'leftResults', 'rightResults')  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        failingSeed: _coconut_typevar_X_6  #118 (line in Coconut source)
        failingArgs: T.List[str]  #118 (line in Coconut source)
        leftResults: T.List[(_coconut.typing.Tuple[Maybe[Condition], _coconut_typevar_O_6])]  #118 (line in Coconut source)
        rightResults: T.List[(_coconut.typing.Tuple[Maybe[Condition], _coconut_typevar_O_6])]  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failingSeed, failingArgs, leftResults, rightResults,) = _coconut.data_field_getters(4)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failingSeed', 'failingArgs', 'leftResults', 'rightResults'))  #118 (line in Coconut source)

class NoExpectedFailure(_coconut_union_FailedProperty[_coconut_typevar_O_6, _coconut_typevar_X_6], _coconut.collections.namedtuple("NoExpectedFailure", ()), _coconut.union_variant):  #125 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ()  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)



if TYPE_CHECKING:  #111 (line in Coconut source)
    FailedProperty: _coconut.typing.TypeAlias = _coconut.typing.Union[CounterExample[_coconut_typevar_O_6, _coconut_typevar_X_6], NoExpectedFailure[_coconut_typevar_O_6, _coconut_typevar_X_6]]  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    _coconut_union_FailedProperty.__union_variants__ = (CounterExample, NoExpectedFailure)  #111 (line in Coconut source)
    _coconut_union_FailedProperty.__union__ = _coconut_union_FailedProperty  #111 (line in Coconut source)
    FailedProperty = _coconut_union_FailedProperty  #111 (line in Coconut source)

def _evaluate(sig: Sig[T.Any, T.Any, T.Any], seed: T.Any) -> _Seen:  #128 (line in Coconut source)
    """Everything that can be seen of a program."""  #129 (line in Coconut source)

    @_coconut_tco  #131 (line in Coconut source)
    def observe(state: T.Any, result: Either[Condition, T.Any]) -> IO[T.Any]:  #131 (line in Coconut source)
        return _coconut_tail_call_of(sig.observe(state, seed).__fmap__)(  #132 (line in Coconut source)
            lambda o: (nothing if (isinstance)(result, Right) else Just(result.x), o))  #133 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(observe, None, lambda: {"T": lambda: T, "Either": lambda: Either, "Condition": lambda: Condition, "IO": lambda: IO})  #131 (line in Coconut source)


    results = unIO(resultsSet(defaultWay, defaultMemType, withSetupAndTeardown(  #136 (line in Coconut source)
        sig.initialise(seed),  #137 (line in Coconut source)
        observe,  #138 (line in Coconut source)
        lambda state: (bind)(forkIO(void(sig.interfere(state, seed))),  #139 (line in Coconut source)
            (lambda _: void(sig.expression(state)))))))  #140 (line in Coconut source)
    return [either(_couldnt_see, ident, result) for result in results]  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_evaluate)  #128 (line in Coconut source)


def _couldnt_see(condition: Condition) -> T.NoReturn:  #146 (line in Coconut source)
    raise ValueError(f"(dejafu) the state couldn't be made or observed: {condition}")  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_couldnt_see)  #146 (line in Coconut source)


def _within(xs: _Seen, ys: _Seen) -> bool:  #150 (line in Coconut source)
    return all((any((sameResult(x, y) for y in ys)) for x in xs))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #150 (line in Coconut source)


if TYPE_CHECKING:  #154 (line in Coconut source)
    _Failing = _coconut.TypeAliasType("_Failing", '_coconut.typing.Callable[[T.List[str]], FailedProperty[T.Any, T.Any]]')  # type: _coconut.typing.TypeAlias  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    _Failing = _coconut_type_alias('_Failing', '_coconut.typing.Callable[[T.List[str]], FailedProperty[T.Any, T.Any]]', _coconut.globals())  #154 (line in Coconut source)



if TYPE_CHECKING:  #157 (line in Coconut source)
    def _check_with_seeds(prop: RefinementProperty[T.Any, T.Any], seeds: T.List[T.Any]) -> _coconut.typing.Optional[_Failing]:  #157 (line in Coconut source)
        """How a property fails (given its arguments), if it does for any of the seeds."""  #157 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #157 (line in Coconut source)
            if _coconut.isinstance(prop, ExpectFailure) or _coconut.isinstance(prop, StrictlyRefines) or _coconut.isinstance(prop, EquivalentTo) or _coconut.isinstance(prop, Refines):  #157 (line in Coconut source)
                pass  #157 (line in Coconut source)
            else:  #157 (line in Coconut source)
                _coconut.match_must_be_total(prop)  #157 (line in Coconut source)
        if _coconut.isinstance(prop, ExpectFailure):  #160 (line in Coconut source)
            _coconut_case_prop_0 = prop.prop  #160 (line in Coconut source)
            return (  #162 (line in Coconut source)
                None  #161 (line in Coconut source)
                if _check_with_seeds(_coconut_case_prop_0, seeds) is not None  #162 (line in Coconut source)
                else const(NoExpectedFailure()))  #163 (line in Coconut source)
        if _coconut.isinstance(prop, StrictlyRefines):  #165 (line in Coconut source)
            _coconut_case_left_0 = prop.left  #165 (line in Coconut source)
            _coconut_case_right_0 = prop.right  #165 (line in Coconut source)
            compared = [_compare(_coconut_case_left_0, _coconut_case_right_0, seed) for seed in seeds]  #166 (line in Coconut source)
            wrong = next((ce for ce, within, _ in compared if not within), None)  #167 (line in Coconut source)
            # (it's enough for there to be more to see on the right with one of the seeds)
            same = (  #169 (line in Coconut source)
                compared[0][0] if compared and all((back for _, _, back in compared)) else None)  #170 (line in Coconut source)
            return (same if wrong is None else wrong)  #172 (line in Coconut source)
        if _coconut.isinstance(prop, EquivalentTo):  #173 (line in Coconut source)
            _coconut_case_left_1 = prop.left  #173 (line in Coconut source)
            _coconut_case_right_1 = prop.right  #173 (line in Coconut source)
            return next((  #173 (line in Coconut source)
                ce  #174 (line in Coconut source)
                for ce, within, back in (_compare(_coconut_case_left_1, _coconut_case_right_1, seed) for seed in seeds)  #175 (line in Coconut source)
                if not within or not back)  #176 (line in Coconut source)
                , None)  #177 (line in Coconut source)
        if _coconut.isinstance(prop, Refines):  #178 (line in Coconut source)
            _coconut_case_left_2 = prop.left  #178 (line in Coconut source)
            _coconut_case_right_2 = prop.right  #178 (line in Coconut source)
            return next((  #178 (line in Coconut source)
                ce  #179 (line in Coconut source)
                for ce, within, _ in (_compare(_coconut_case_left_2, _coconut_case_right_2, seed) for seed in seeds)  #180 (line in Coconut source)
                if not within)  #181 (line in Coconut source)
                , None)  #182 (line in Coconut source)


        raise _coconut.NotImplementedError  #157 (line in Coconut source)
else:  #157 (line in Coconut source)
    @_coconut_match_params('1 prop, seeds', {"prop": 'RefinementProperty[T.Any, T.Any]', "seeds": 'T.List[T.Any]', "return": '_coconut.typing.Optional[_Failing]'})  #157 (line in Coconut source)
    def _check_with_seeds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)
        """How a property fails (given its arguments), if it does for any of the seeds."""  #157 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #157 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #157 (line in Coconut source)
        if not _coconut_match_check_0:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("seeds" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("seeds")  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ExpectFailure):  #160 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is ExpectFailure and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, ExpectFailure, 'ExpectFailure', 1)  #160 (line in Coconut source)
                    _coconut_match_set_name_seeds = _coconut_match_temp_1  #160 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #160 (line in Coconut source)
                        _coconut_match_set_name_prop = _coconut_match_temp_2[0]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_match_check_0:  #160 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #160 (line in Coconut source)
                seeds = _coconut_match_set_name_seeds  #160 (line in Coconut source)

                return (  #162 (line in Coconut source)
                    None  #161 (line in Coconut source)
                    if _check_with_seeds(prop, seeds) is not None  #162 (line in Coconut source)
                    else const(NoExpectedFailure()))  #163 (line in Coconut source)

        if not _coconut_match_check_0:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("seeds" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #165 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("seeds")  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, StrictlyRefines):  #165 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is StrictlyRefines and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, StrictlyRefines, 'StrictlyRefines', 2)  #165 (line in Coconut source)
                    _coconut_match_set_name_seeds = _coconut_match_temp_4  #165 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #165 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_5[0]  #165 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_5[1]  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_0 = True  #165 (line in Coconut source)
            if _coconut_match_check_0:  #165 (line in Coconut source)
                left = _coconut_match_set_name_left  #165 (line in Coconut source)
                right = _coconut_match_set_name_right  #165 (line in Coconut source)
                seeds = _coconut_match_set_name_seeds  #165 (line in Coconut source)

                compared = [_compare(left, right, seed) for seed in seeds]  #166 (line in Coconut source)
                wrong = next((ce for ce, within, _ in compared if not within), None)  #167 (line in Coconut source)

                same = (  #169 (line in Coconut source)
                    compared[0][0] if compared and all((back for _, _, back in compared)) else None)  #170 (line in Coconut source)
                return (same if wrong is None else wrong)  #172 (line in Coconut source)

        if not _coconut_match_check_0:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("seeds" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #173 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("seeds")  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, EquivalentTo):  #173 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is EquivalentTo and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, EquivalentTo, 'EquivalentTo', 2)  #173 (line in Coconut source)
                    _coconut_match_set_name_seeds = _coconut_match_temp_7  #173 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #173 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_8[0]  #173 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_8[1]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_0 = True  #173 (line in Coconut source)
            if _coconut_match_check_0:  #173 (line in Coconut source)
                left = _coconut_match_set_name_left  #173 (line in Coconut source)
                right = _coconut_match_set_name_right  #173 (line in Coconut source)
                seeds = _coconut_match_set_name_seeds  #173 (line in Coconut source)

                return next((  #173 (line in Coconut source)
                    ce  #174 (line in Coconut source)
                    for ce, within, back in (_compare(left, right, seed) for seed in seeds)  #175 (line in Coconut source)
                    if not within or not back)  #176 (line in Coconut source)
                    , None)  #177 (line in Coconut source)

        if not _coconut_match_check_0:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #178 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("seeds" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #178 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("seeds")  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Refines):  #178 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Refines and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, Refines, 'Refines', 2)  #178 (line in Coconut source)
                    _coconut_match_set_name_seeds = _coconut_match_temp_10  #178 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #178 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_11[0]  #178 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_11[1]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_0 = True  #178 (line in Coconut source)
            if _coconut_match_check_0:  #178 (line in Coconut source)
                left = _coconut_match_set_name_left  #178 (line in Coconut source)
                right = _coconut_match_set_name_right  #178 (line in Coconut source)
                seeds = _coconut_match_set_name_seeds  #178 (line in Coconut source)

                return next((  #178 (line in Coconut source)
                    ce  #179 (line in Coconut source)
                    for ce, within, _ in (_compare(left, right, seed) for seed in seeds)  #180 (line in Coconut source)
                    if not within)  #181 (line in Coconut source)
                    , None)  #182 (line in Coconut source)



        if _coconut_match_check_0 is False:  #157 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _check_with_seeds', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)




def _compare(  #185 (line in Coconut source)
    left: Sig[T.Any, T.Any, T.Any],  #186 (line in Coconut source)
    right: Sig[T.Any, T.Any, T.Any],  #187 (line in Coconut source)
    seed: T.Any) -> (  #188 (line in Coconut source)
    _coconut.typing.Tuple[_Failing, bool, bool]):  #189 (line in Coconut source)
    """A counterexample of a seed, and whether the left can do no more than the right and the other way around."""  #190 (line in Coconut source)
    lefts = _evaluate(left, seed)  #191 (line in Coconut source)
    rights = _evaluate(right, seed)  #192 (line in Coconut source)
    return (  #193 (line in Coconut source)
        lambda args: CounterExample(seed, args, lefts, rights),  #194 (line in Coconut source)
        _within(lefts, rights),  #195 (line in Coconut source)
        _within(rights, lefts))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compare)  #185 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def _first_values(n: int, tp: T.Any) -> T.List[T.Any]:  #200 (line in Coconut source)
    """The first values of a type, from as deep as it takes to have that many."""  #201 (line in Coconut source)
    found = (observeMany(n, runSeries(depth, series(tp))) for depth in range(n + 1))  #202 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := next((xs for xs in found if len(xs) == n), None)) is None:  #203 (line in Coconut source)
        return _coconut_tail_call_of(observeMany)(  #203 (line in Coconut source)
            n, runSeries(n, series(tp)))  #204 (line in Coconut source)
    return __coconut_none_coalesce_0__  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_values)  #200 (line in Coconut source)


if TYPE_CHECKING:  #208 (line in Coconut source)
    def _cases(prop: T.Any, n: int) -> T.List[(_coconut.typing.Tuple[T.List[str], RefinementProperty[T.Any, T.Any]])]:  #208 (line in Coconut source)
        """The first properties that a function gives, and the arguments of each."""  #208 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(RefinementProperty, _coconut.typing.cast(RefinementProperty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #211 (line in Coconut source)
        if _coconut.is_instance(prop, _coconut_case_instance_0):  #211 (line in Coconut source)
            _coconut_case_prop_1 = prop  #211 (line in Coconut source)
            return [([], _coconut_case_prop_1),]  #211 (line in Coconut source)
        types = tuple((_known_type(tp) for tp in _param_types(prop)))  #213 (line in Coconut source)
        return [  #214 (line in Coconut source)
            ([*map(_shown, args), *more], inner)  #215 (line in Coconut source)
            for args in _first_values(n, T.Tuple[types] if types else T.Tuple[()])  #216 (line in Coconut source)
            for more, inner in _cases(prop(*args), n)  #217 (line in Coconut source)
            ][:n]  #218 (line in Coconut source)


else:  #208 (line in Coconut source)
    @_coconut_match_params('0 prop, n', {"prop": 'T.Any', "n": 'int', "return": 'T.List[(_coconut.typing.Tuple[T.List[str], RefinementProperty[T.Any, T.Any]])]'})  #208 (line in Coconut source)
    def _cases(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)
        """The first properties that a function gives, and the arguments of each."""  #208 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #208 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #208 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
        if not _coconut_match_check_1:  #211 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prop" not in _coconut_match_kwargs):  #211 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], RefinementProperty):  #211 (line in Coconut source)
                    _coconut_match_set_name_prop = _coconut_match_args[0]  #211 (line in Coconut source)
                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                        _coconut_match_check_1 = True  #211 (line in Coconut source)
            if _coconut_match_check_1:  #211 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #211 (line in Coconut source)

                return [([], prop),]  #211 (line in Coconut source)

        if not _coconut_match_check_1:  #212 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("prop" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prop")  #212 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #212 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_12  #212 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_13  #212 (line in Coconut source)
                if not _coconut_match_kwargs:  #212 (line in Coconut source)
                    _coconut_match_check_1 = True  #212 (line in Coconut source)
            if _coconut_match_check_1:  #212 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #212 (line in Coconut source)
                n = _coconut_match_set_name_n  #212 (line in Coconut source)

                types = tuple((_known_type(tp) for tp in _param_types(prop)))  #213 (line in Coconut source)
                return [([*map(_shown, args), *more], inner)  #215 (line in Coconut source)
                    for args in _first_values(n, T.Tuple[types] if types else T.Tuple[()])  #216 (line in Coconut source)
                    for more, inner in _cases(prop(*args), n)  #217 (line in Coconut source)
                    ][:n]  #218 (line in Coconut source)



        if _coconut_match_check_1 is False:  #208 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cases', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)




def _known_type(tp: T.Any) -> T.Any:  #221 (line in Coconut source)
    return int if tp is T.Any else tp  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_known_type)  #221 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _seed_type(prop: T.Any) -> T.Any:  #224 (line in Coconut source)
    """The type of the seeds, by an annotation in one of the programs, or int."""  #225 (line in Coconut source)
    while True:  #224 (line in Coconut source)
        _coconut_case_match_to_0 = prop  #225 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #227 (line in Coconut source)
        if TYPE_CHECKING:  #227 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #227 (line in Coconut source)
            inner = _coconut.unmatched  #227 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, ExpectFailure):  #227 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ExpectFailure and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, ExpectFailure, 'ExpectFailure', 1)  #227 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #227 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_14[0]  #227 (line in Coconut source)
                _coconut_case_match_check_0 = True  #227 (line in Coconut source)
        if _coconut_case_match_check_0:  #227 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #227 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #227 (line in Coconut source)
            try:  #227 (line in Coconut source)
                _coconut_tre_check_0 = _seed_type is _coconut_recursive_func_0  #227 (line in Coconut source)
            except _coconut.NameError:  #227 (line in Coconut source)
                _coconut_tre_check_0 = False  #227 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #227 (line in Coconut source)
                (prop,) = (inner,)  #227 (line in Coconut source)
                continue  #227 (line in Coconut source)
            else:  #227 (line in Coconut source)
                return _coconut_tail_call_of(_seed_type)(inner)  #227 (line in Coconut source)

        if TYPE_CHECKING:  #228 (line in Coconut source)
            assert not _coconut.isinstance(prop, ExpectFailure)  #231 (line in Coconut source)
        return next((  #228 (line in Coconut source)
                tp  #230 (line in Coconut source)
                for sig in (prop.left, prop.right)  #231 (line in Coconut source)
                for func, i in (  #232 (line in Coconut source)
                    (sig.initialise, 0), (sig.observe, 1), (sig.interfere, 1))  #233 (line in Coconut source)
                if (tp := _annotation(func, i)) is not T.Any),  #235 (line in Coconut source)
            int)  #237 (line in Coconut source)
        return None  #224 (line in Coconut source)


_coconut_recursive_func_0 = _seed_type  #224 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seed_type)  #224 (line in Coconut source)


def _annotation(func: T.Any, i: int) -> T.Any:  #241 (line in Coconut source)
    """The type of a function's i-th parameter, if it says."""  #242 (line in Coconut source)
    types = _param_types(func) if _inspect.isfunction(func) else []  #243 (line in Coconut source)
    return types[i] if len(types) > i and not (isinstance)(types[i], T.TypeVar) else T.Any  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_annotation)  #241 (line in Coconut source)


def _outcomes(  #247 (line in Coconut source)
    seeds: int,  #248 (line in Coconut source)
    values: int,  #249 (line in Coconut source)
    prop: T.Any,  #250 (line in Coconut source)
    seed_type: T.Any) -> _coconut.typing.Iterable[(_coconut.typing.Optional[FailedProperty[T.Any, T.Any]])]:  #251 (line in Coconut source)
    """How each of the properties that a function gives failed, if it did."""  #253 (line in Coconut source)
    return (  #254 (line in Coconut source)
        None if failing is None else failing(args)  #255 (line in Coconut source)
        for args, failing in (  #256 (line in Coconut source)
            (args, _check_with_seeds(inner, _first_values(  #257 (line in Coconut source)
                seeds, _seed_type(inner) if seed_type is None else seed_type)))  #258 (line in Coconut source)
            for args, inner in _cases(prop, values)))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outcomes)  #247 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def checkFor(  #265 (line in Coconut source)
    seeds: int,  #266 (line in Coconut source)
    values: int,  #267 (line in Coconut source)
    prop: T.Any,  #268 (line in Coconut source)
    seed_type: T.Any=None  #269 (line in Coconut source)
    ) -> IO[Maybe[FailedProperty[T.Any, T.Any]]]:  #270 (line in Coconut source)
    """
    checkFor :: (Testable p, Listable (X p)) => Int -> Int -> p
        -> IO (Maybe (FailedProperty (O p) (X p)))
    -- how a property fails, if it does for the first seeds and arguments. The
    --  type of the seeds is an extra parameter, or found by the annotations of
    --  the functions of a Sig, or int
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (lambda failed: nothing if failed is None else Just(failed))(  #278 (line in Coconut source)
        next(filter((_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ())), _outcomes(seeds, values, prop, seed_type)), None)))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkFor)  #265 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def check_(  #283 (line in Coconut source)
    prop: T.Any,  #284 (line in Coconut source)
    seed_type: T.Any=None  #285 (line in Coconut source)
    ) -> IO[Maybe[FailedProperty[T.Any, T.Any]]]:  #286 (line in Coconut source)
    """
    check' :: (Testable p, Listable (X p)) => p -> IO (Maybe (FailedProperty (O p) (X p)))
    -- checkFor, with 10 seeds and 100 values
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(checkFor)(10, 100, prop, seed_type)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check_)  #283 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def counterExamples(  #294 (line in Coconut source)
    seeds: int,  #295 (line in Coconut source)
    values: int,  #296 (line in Coconut source)
    prop: T.Any,  #297 (line in Coconut source)
    seed_type: T.Any=None  #298 (line in Coconut source)
    ) -> IO[T.List[FailedProperty[T.Any, T.Any]]]:  #299 (line in Coconut source)
    """
    counterExamples :: (Testable p, Listable (X p)) => Int -> Int -> p
        -> IO [FailedProperty (O p) (X p)]
    -- how a property fails for each of the arguments that it does for
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: [  #305 (line in Coconut source)
        failed  #306 (line in Coconut source)
        for failed in _outcomes(seeds, values, prop, seed_type)  #307 (line in Coconut source)
        if failed is not None])  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterExamples)  #294 (line in Coconut source)


def _show_failed(failed: FailedProperty[T.Any, T.Any]) -> str:  #312 (line in Coconut source)
    _coconut_case_match_to_1 = failed  #313 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #314 (line in Coconut source)
    if TYPE_CHECKING:  #314 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #314 (line in Coconut source)
        _coconut_match_set_name_seed = _coconut.unmatched  #314 (line in Coconut source)
        _coconut_match_set_name_args = _coconut.unmatched  #314 (line in Coconut source)
        _coconut_match_set_name_lefts = _coconut.unmatched  #314 (line in Coconut source)
        _coconut_match_set_name_rights = _coconut.unmatched  #314 (line in Coconut source)
        seed = _coconut.unmatched  #314 (line in Coconut source)
        args = _coconut.unmatched  #314 (line in Coconut source)
        lefts = _coconut.unmatched  #314 (line in Coconut source)
        rights = _coconut.unmatched  #314 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, CounterExample):  #314 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is CounterExample and _coconut.len(_coconut_case_match_to_1) == 4 else _coconut_match_data_fields(_coconut_case_match_to_1, CounterExample, 'CounterExample', 4)  #314 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #314 (line in Coconut source)
            _coconut_match_set_name_seed = _coconut_match_temp_15[0]  #314 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_match_temp_15[1]  #314 (line in Coconut source)
            _coconut_match_set_name_lefts = _coconut_match_temp_15[2]  #314 (line in Coconut source)
            _coconut_match_set_name_rights = _coconut_match_temp_15[3]  #314 (line in Coconut source)
            _coconut_case_match_check_1 = True  #314 (line in Coconut source)
    if _coconut_case_match_check_1:  #314 (line in Coconut source)
        seed = _coconut_match_set_name_seed  #314 (line in Coconut source)
        args = _coconut_match_set_name_args  #314 (line in Coconut source)
        lefts = _coconut_match_set_name_lefts  #314 (line in Coconut source)
        rights = _coconut_match_set_name_rights  #314 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #314 (line in Coconut source)
        return "\n".join([  #314 (line in Coconut source)
            f"*** Failure: {''.join([arg + ' ' for arg in args])}(seed {_shown(seed)})",  #315 (line in Coconut source)
            "    left:  " + _shown(lefts),  #316 (line in Coconut source)
            "    right: " + _shown(rights)])  #317 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #319 (line in Coconut source)
        if TYPE_CHECKING:  #319 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #319 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, NoExpectedFailure):  #319 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is NoExpectedFailure and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, NoExpectedFailure, 'NoExpectedFailure', 0)  #319 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #319 (line in Coconut source)
                _coconut_case_match_check_1 = True  #319 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #319 (line in Coconut source)
            return "*** Failure: passed, but expected failure."  #319 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #313 (line in Coconut source)
        if TYPE_CHECKING:  #313 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #313 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, CounterExample) or _coconut.isinstance(_coconut_case_match_to_1, NoExpectedFailure):  #313 (line in Coconut source)
                _coconut.match_already_handled()  #313 (line in Coconut source)
            else:  #313 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #313 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #313 (line in Coconut source)

    raise _coconut_MatchError('match failed:', _coconut_case_match_to_1)  #313 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_failed)  #312 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def check(prop: T.Any, seed_type: T.Any=None) -> IO[bool]:  #322 (line in Coconut source)
    """
    check :: (Testable p, Listable (X p), Show (X p), Show (O p)) => p -> IO Bool
    -- whether a property holds, after printing how it fails if it doesn't
    """  #326 (line in Coconut source)

    def run() -> bool:  #328 (line in Coconut source)
        _coconut_case_match_to_2 = unIO(check_(prop, seed_type))  #329 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #330 (line in Coconut source)
        if TYPE_CHECKING:  #330 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #330 (line in Coconut source)
            _coconut_match_set_name_failed = _coconut.unmatched  #330 (line in Coconut source)
            failed = _coconut.unmatched  #330 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #330 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #330 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #330 (line in Coconut source)
                _coconut_match_set_name_failed = _coconut_match_temp_17[0]  #330 (line in Coconut source)
                _coconut_case_match_check_2 = True  #330 (line in Coconut source)
        if _coconut_case_match_check_2:  #330 (line in Coconut source)
            failed = _coconut_match_set_name_failed  #330 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #330 (line in Coconut source)
            unIO(putStrLn(_show_failed(failed)))  #331 (line in Coconut source)
            return False  #332 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #333 (line in Coconut source)
            if TYPE_CHECKING:  #333 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #333 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #333 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #333 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #333 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #333 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #333 (line in Coconut source)
                unIO(putStrLn("+++ OK"))  #334 (line in Coconut source)
                return True  #335 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #329 (line in Coconut source)
            if TYPE_CHECKING:  #329 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #329 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #329 (line in Coconut source)
                    _coconut.match_already_handled()  #329 (line in Coconut source)
                else:  #329 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #329 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #329 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"bool": lambda: bool})  #328 (line in Coconut source)


    return _coconut_tail_call_of(IO)(run)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #322 (line in Coconut source)


__all__ = [  #340 (line in Coconut source)
    "Sig",  #341 (line in Coconut source)
    "RefinementProperty",  #342 (line in Coconut source)
    "expectFailure",  #343 (line in Coconut source)
    "refines",  #344 (line in Coconut source)
    "strictlyRefines",  #345 (line in Coconut source)
    "equivalentTo",  #346 (line in Coconut source)
    "FailedProperty",  #347 (line in Coconut source)
    "CounterExample",  #348 (line in Coconut source)
    "NoExpectedFailure",  #349 (line in Coconut source)
    "check",  #350 (line in Coconut source)
    "check_",  #351 (line in Coconut source)
    "checkFor",  #352 (line in Coconut source)
    "counterExamples"]  #353 (line in Coconut source)
