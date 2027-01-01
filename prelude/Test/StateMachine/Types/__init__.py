#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x15bb46ab

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Test/StateMachine/Types/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.StateMachine.Types: state machines, commands, and what happens when
they run.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.deriving import Read  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Monad import pure  #11 (line in Coconut source)
from prelude.Control.Monad.State import runState  #12 (line in Coconut source)
from prelude.Control.Monad.State import State  #12 (line in Coconut source)
from prelude.Data.Tree import Node  #13 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #14 (line in Coconut source)
from prelude.Test.StateMachine.Logic import Logic  #15 (line in Coconut source)
from prelude.Test.StateMachine.Types.Rank2 import references  #16 (line in Coconut source)
from prelude.Test.StateMachine.Types.Rank2 import traverse  #16 (line in Coconut source)
from prelude.Test.StateMachine.Types.References import Concrete  #17 (line in Coconut source)
from prelude.Test.StateMachine.Types.References import Opaque  #17 (line in Coconut source)
from prelude.Test.StateMachine.Types.References import Reference  #17 (line in Coconut source)
from prelude.Test.StateMachine.Types.References import Symbolic  #17 (line in Coconut source)
from prelude.Test.StateMachine.Types.References import Var  #17 (line in Coconut source)
from prelude.Test.StateMachine.Types.References import concrete  #17 (line in Coconut source)
from prelude.Test.StateMachine.Types.References import opaque  #17 (line in Coconut source)
from prelude.Test.StateMachine.Types.References import reference  #17 (line in Coconut source)


# Making symbolic references:


@deriving(Ord)  #25 (line in Coconut source)
class Counter(_coconut.NamedTuple("Counter", [("count_", 'int')])):  #26 (line in Coconut source)
    """
    newtype Counter = Counter Int
    """  #29 (line in Coconut source)


    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('count_',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        count_: int  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (count_,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('count_',))  #26 (line in Coconut source)

newCounter = Counter(0)  #32 (line in Coconut source)


#: newtype GenSym a = GenSym (State Counter a)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    GenSym = _coconut.TypeAliasType("GenSym", 'State[Counter, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    GenSym = _coconut_type_alias('GenSym', 'State[Counter, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #36 (line in Coconut source)



def _next_reference(c: Counter) -> (_coconut.typing.Tuple[Reference[T.Any], Counter]):  #39 (line in Coconut source)
    return (Reference(Symbolic(Var(c.count_))), Counter(c.count_ + 1))  #40 (line in Coconut source)


#: genSym :: Typeable a => GenSym (Reference a Symbolic)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_reference)  #39 (line in Coconut source)


genSym: GenSym[Reference[T.Any]] = State(_next_reference)  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #47 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def runGenSym(m: GenSym[_coconut_typevar_A_1], counter: Counter) -> (_coconut.typing.Tuple[_coconut_typevar_A_1, Counter]):  #47 (line in Coconut source)
    """
    runGenSym :: GenSym a -> Counter -> (a, Counter)
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(runState)(m, counter)  #51 (line in Coconut source)


# State machines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGenSym)  #47 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def noCleanup(model: T.Any) -> IO[Unit]:  #57 (line in Coconut source)
    """
    noCleanup :: Monad m => model Concrete -> m ()
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noCleanup)  #57 (line in Coconut source)


def _never_shrunk(model: T.Any, cmd: T.Any) -> _coconut.typing.Iterable[T.Any]:  #64 (line in Coconut source)
    return ()  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_never_shrunk)  #64 (line in Coconut source)


_coconut_typevar_Model_0 = _coconut.typing.TypeVar("_coconut_typevar_Model_0", infer_variance=True)  #67 (line in Coconut source)
_coconut_typevar_Cmd_0 = _coconut.typing.TypeVar("_coconut_typevar_Cmd_0", infer_variance=True)  #67 (line in Coconut source)
_coconut_typevar_Resp_0 = _coconut.typing.TypeVar("_coconut_typevar_Resp_0", infer_variance=True)  #67 (line in Coconut source)
if TYPE_CHECKING:  #67 (line in Coconut source)
    class _coconut_data_fields_StateMachine(_coconut.typing.Tuple['_coconut_typevar_Model_0', '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0], _coconut_typevar_Model_0]', '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], _coconut.typing.Union[Logic, bool]]', '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0], _coconut.typing.Union[Logic, bool]]', '_coconut.typing.Callable[[_coconut_typevar_Model_0], _coconut.typing.Optional[Gen[_coconut_typevar_Cmd_0]]]', '_coconut.typing.Callable[[_coconut_typevar_Cmd_0], IO[_coconut_typevar_Resp_0]]', '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], GenSym[_coconut_typevar_Resp_0]]', '_coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_Model_0], _coconut.typing.Union[Logic, bool]])]', '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], _coconut.typing.Iterable[_coconut_typevar_Cmd_0]]', '_coconut.typing.Callable[[_coconut_typevar_Model_0], IO[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0]):  #67 (line in Coconut source)
        __match_args__ = ('initModel', 'transition', 'precondition', 'postcondition', 'generator', 'semantics', 'mock', 'invariant', 'shrinker', 'cleanup')  #67 (line in Coconut source)
        def __new__(cls,  #67 (line in Coconut source)
            initModel: '_coconut_typevar_Model_0',  #68 (line in Coconut source)
            transition: '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0], _coconut_typevar_Model_0]',  #69 (line in Coconut source)
            precondition: '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], _coconut.typing.Union[Logic, bool]]',  #70 (line in Coconut source)
            postcondition: '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0], _coconut.typing.Union[Logic, bool]]',  #71 (line in Coconut source)
            generator: '_coconut.typing.Callable[[_coconut_typevar_Model_0], _coconut.typing.Optional[Gen[_coconut_typevar_Cmd_0]]]',  #72 (line in Coconut source)
            semantics: '_coconut.typing.Callable[[_coconut_typevar_Cmd_0], IO[_coconut_typevar_Resp_0]]',  #73 (line in Coconut source)
            mock: '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], GenSym[_coconut_typevar_Resp_0]]',  #74 (line in Coconut source)
            invariant: '_coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_Model_0], _coconut.typing.Union[Logic, bool]])]',  #75 (line in Coconut source)
            shrinker: '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], _coconut.typing.Iterable[_coconut_typevar_Cmd_0]]',  #76 (line in Coconut source)
            cleanup: '_coconut.typing.Callable[[_coconut_typevar_Model_0], IO[T.Any]]'):  #77 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def initModel(self) -> '_coconut_typevar_Model_0':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def transition(self) -> '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0], _coconut_typevar_Model_0]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def precondition(self) -> '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], _coconut.typing.Union[Logic, bool]]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def postcondition(self) -> '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0], _coconut.typing.Union[Logic, bool]]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def generator(self) -> '_coconut.typing.Callable[[_coconut_typevar_Model_0], _coconut.typing.Optional[Gen[_coconut_typevar_Cmd_0]]]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def semantics(self) -> '_coconut.typing.Callable[[_coconut_typevar_Cmd_0], IO[_coconut_typevar_Resp_0]]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def mock(self) -> '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], GenSym[_coconut_typevar_Resp_0]]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def invariant(self) -> '_coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_Model_0], _coconut.typing.Union[Logic, bool]])]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def shrinker(self) -> '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], _coconut.typing.Iterable[_coconut_typevar_Cmd_0]]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def cleanup(self) -> '_coconut.typing.Callable[[_coconut_typevar_Model_0], IO[T.Any]]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    class _coconut_data_fields_StateMachine(_coconut.NamedTuple("StateMachine", [("initModel", '_coconut_typevar_Model_0'), ("transition", '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0], _coconut_typevar_Model_0]'), ("precondition", '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], _coconut.typing.Union[Logic, bool]]'), ("postcondition", '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0], _coconut.typing.Union[Logic, bool]]'), ("generator", '_coconut.typing.Callable[[_coconut_typevar_Model_0], _coconut.typing.Optional[Gen[_coconut_typevar_Cmd_0]]]'), ("semantics", '_coconut.typing.Callable[[_coconut_typevar_Cmd_0], IO[_coconut_typevar_Resp_0]]'), ("mock", '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], GenSym[_coconut_typevar_Resp_0]]'), ("invariant", '_coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_Model_0], _coconut.typing.Union[Logic, bool]])]'), ("shrinker", '_coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], _coconut.typing.Iterable[_coconut_typevar_Cmd_0]]'), ("cleanup", '_coconut.typing.Callable[[_coconut_typevar_Model_0], IO[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0]):  #67 (line in Coconut source)
        __slots__ = ()  #67 (line in Coconut source)
class StateMachine(_coconut_data_fields_StateMachine[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0], _coconut.typing.Generic[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0]):  #67 (line in Coconut source)
    """
    data StateMachine model cmd m resp = StateMachine
        { initModel :: forall r. model r
        , transition :: forall r. (Show1 r, Ord1 r) => model r -> cmd r -> resp r -> model r
        , precondition :: model Symbolic -> cmd Symbolic -> Logic
        , postcondition :: model Concrete -> cmd Concrete -> resp Concrete -> Logic
        , invariant :: Maybe (model Concrete -> Logic)
        , generator :: model Symbolic -> Maybe (Gen (cmd Symbolic))
        , shrinker :: model Symbolic -> cmd Symbolic -> [cmd Symbolic]
        , semantics :: cmd Concrete -> m (resp Concrete)
        , mock :: model Symbolic -> cmd Symbolic -> GenSym (resp Symbolic)
        , cleanup :: model Concrete -> m ()
        }
    -- a model of something with a state: what commands there are (generator, which can give
    -- None for when there are no more, and precondition), what they do (semantics), how they change
    -- the model (transition, from what the command gave), what has to be true of what they give
    -- (postcondition), and what they could give (mock, which makes references with genSym).
    -- The last three fields can be left out, so they're last here. Commands are run in IO
    """  #97 (line in Coconut source)


    # Commands:


    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('initModel', 'transition', 'precondition', 'postcondition', 'generator', 'semantics', 'mock', 'invariant', 'shrinker', 'cleanup')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        initModel: _coconut_typevar_Model_0  #67 (line in Coconut source)
        transition: _coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0], _coconut_typevar_Model_0]  #67 (line in Coconut source)
        precondition: _coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], _coconut.typing.Union[Logic, bool]]  #67 (line in Coconut source)
        postcondition: _coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0], _coconut.typing.Union[Logic, bool]]  #67 (line in Coconut source)
        generator: _coconut.typing.Callable[[_coconut_typevar_Model_0], _coconut.typing.Optional[Gen[_coconut_typevar_Cmd_0]]]  #67 (line in Coconut source)
        semantics: _coconut.typing.Callable[[_coconut_typevar_Cmd_0], IO[_coconut_typevar_Resp_0]]  #67 (line in Coconut source)
        mock: _coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], GenSym[_coconut_typevar_Resp_0]]  #67 (line in Coconut source)
        invariant: _coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_Model_0], _coconut.typing.Union[Logic, bool]])]  #67 (line in Coconut source)
        shrinker: _coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], _coconut.typing.Iterable[_coconut_typevar_Cmd_0]]  #67 (line in Coconut source)
        cleanup: _coconut.typing.Callable[[_coconut_typevar_Model_0], IO[T.Any]]  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (initModel, transition, precondition, postcondition, generator, semantics, mock, invariant, shrinker, cleanup,) = _coconut.data_field_getters(10)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    def __new__(cls,  #67 (line in Coconut source)
        initModel: _coconut_typevar_Model_0,  #68 (line in Coconut source)
        transition: _coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0], _coconut_typevar_Model_0],  #69 (line in Coconut source)
        precondition: _coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], _coconut.typing.Union[Logic, bool]],  #70 (line in Coconut source)
        postcondition: _coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0, _coconut_typevar_Resp_0], _coconut.typing.Union[Logic, bool]],  #71 (line in Coconut source)
        generator: _coconut.typing.Callable[[_coconut_typevar_Model_0], _coconut.typing.Optional[Gen[_coconut_typevar_Cmd_0]]],  #72 (line in Coconut source)
        semantics: _coconut.typing.Callable[[_coconut_typevar_Cmd_0], IO[_coconut_typevar_Resp_0]],  #73 (line in Coconut source)
        mock: _coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], GenSym[_coconut_typevar_Resp_0]],  #74 (line in Coconut source)
        invariant: _coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_Model_0], _coconut.typing.Union[Logic, bool]])]=None,  #75 (line in Coconut source)
        shrinker: _coconut.typing.Callable[[_coconut_typevar_Model_0, _coconut_typevar_Cmd_0], _coconut.typing.Iterable[_coconut_typevar_Cmd_0]]=_never_shrunk,  #76 (line in Coconut source)
        cleanup: _coconut.typing.Callable[[_coconut_typevar_Model_0], IO[T.Any]]=noCleanup):  #77 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (initModel, transition, precondition, postcondition, generator, semantics, mock, invariant, shrinker, cleanup))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _coconut_data_defaults = {7: __new__.__defaults__[0], 8: __new__.__defaults__[1], 9: __new__.__defaults__[2]}  #67 (line in Coconut source)
        _field_defaults = {"invariant": __new__.__defaults__[0], "shrinker": __new__.__defaults__[1], "cleanup": __new__.__defaults__[2]}  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('initModel', 'transition', 'precondition', 'postcondition', 'generator', 'semantics', 'mock', 'invariant', 'shrinker', 'cleanup'))  #67 (line in Coconut source)

_coconut_typevar_Cmd_1 = _coconut.typing.TypeVar("_coconut_typevar_Cmd_1", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_Resp_1 = _coconut.typing.TypeVar("_coconut_typevar_Resp_1", infer_variance=True)  #104 (line in Coconut source)
if TYPE_CHECKING:  #104 (line in Coconut source)
    class _coconut_data_fields_Command(_coconut.typing.Tuple['_coconut_typevar_Cmd_1', '_coconut_typevar_Resp_1', '_coconut.typing.Sequence[Var]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Cmd_1, _coconut_typevar_Resp_1]):  #104 (line in Coconut source)
        __match_args__ = ('command', 'response', 'vars_')  #104 (line in Coconut source)
        def __new__(cls, command: '_coconut_typevar_Cmd_1', response: '_coconut_typevar_Resp_1', vars_: '_coconut.typing.Sequence[Var]'):  #104 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def command(self) -> '_coconut_typevar_Cmd_1':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def response(self) -> '_coconut_typevar_Resp_1':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def vars_(self) -> '_coconut.typing.Sequence[Var]':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    class _coconut_data_fields_Command(_coconut.NamedTuple("Command", [("command", '_coconut_typevar_Cmd_1'), ("response", '_coconut_typevar_Resp_1'), ("vars_", '_coconut.typing.Sequence[Var]')]), _coconut.typing.Generic[_coconut_typevar_Cmd_1, _coconut_typevar_Resp_1]):  #104 (line in Coconut source)
        __slots__ = ()  #104 (line in Coconut source)
@deriving(Read)  #103 (line in Coconut source)
class Command(_coconut_data_fields_Command[_coconut_typevar_Cmd_1, _coconut_typevar_Resp_1], _coconut.typing.Generic[_coconut_typevar_Cmd_1, _coconut_typevar_Resp_1]):  #104 (line in Coconut source)
    """
    data Command cmd resp = Command (cmd Symbolic) (resp Symbolic) [Var]
    -- with what mock says that it gives, and the references in that
    """  #108 (line in Coconut source)


    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('command', 'response', 'vars_')  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        command: _coconut_typevar_Cmd_1  #104 (line in Coconut source)
        response: _coconut_typevar_Resp_1  #104 (line in Coconut source)
        vars_: _coconut.typing.Sequence[Var]  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (command, response, vars_,) = _coconut.data_field_getters(3)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('command', 'response', 'vars_'))  #104 (line in Coconut source)

_coconut_typevar_Cmd_2 = _coconut.typing.TypeVar("_coconut_typevar_Cmd_2", infer_variance=True)  #111 (line in Coconut source)

def getCommand(c: Command[_coconut_typevar_Cmd_2, T.Any]) -> _coconut_typevar_Cmd_2:  #111 (line in Coconut source)
    """
    getCommand :: Command cmd resp -> cmd Symbolic
    """  #114 (line in Coconut source)
    return c.command  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCommand)  #111 (line in Coconut source)


_coconut_typevar_Cmd_3 = _coconut.typing.TypeVar("_coconut_typevar_Cmd_3", infer_variance=True)  #119 (line in Coconut source)
_coconut_typevar_Resp_2 = _coconut.typing.TypeVar("_coconut_typevar_Resp_2", infer_variance=True)  #119 (line in Coconut source)
if TYPE_CHECKING:  #119 (line in Coconut source)
    class _coconut_data_fields_Commands(_coconut.typing.Tuple['_coconut.typing.Sequence[Command[_coconut_typevar_Cmd_3, _coconut_typevar_Resp_2]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Cmd_3, _coconut_typevar_Resp_2]):  #119 (line in Coconut source)
        __match_args__ = ('unCommands',)  #119 (line in Coconut source)
        def __new__(cls, unCommands: '_coconut.typing.Sequence[Command[_coconut_typevar_Cmd_3, _coconut_typevar_Resp_2]]'):  #119 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #119 (line in Coconut source)
        @_coconut.property  #119 (line in Coconut source)
        def unCommands(self) -> '_coconut.typing.Sequence[Command[_coconut_typevar_Cmd_3, _coconut_typevar_Resp_2]]':  #119 (line in Coconut source)
            raise _coconut.NotImplementedError()  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    class _coconut_data_fields_Commands(_coconut.NamedTuple("Commands", [("unCommands", '_coconut.typing.Sequence[Command[_coconut_typevar_Cmd_3, _coconut_typevar_Resp_2]]')]), _coconut.typing.Generic[_coconut_typevar_Cmd_3, _coconut_typevar_Resp_2]):  #119 (line in Coconut source)
        __slots__ = ()  #119 (line in Coconut source)
@deriving(Read)  #118 (line in Coconut source)
class Commands(_coconut_data_fields_Commands[_coconut_typevar_Cmd_3, _coconut_typevar_Resp_2], _coconut.typing.Generic[_coconut_typevar_Cmd_3, _coconut_typevar_Resp_2]):  #119 (line in Coconut source)
    """
    newtype Commands cmd resp = Commands {unCommands :: [Command cmd resp]}
    """  #122 (line in Coconut source)

    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('unCommands',)  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        unCommands: _coconut.typing.Sequence[Command[_coconut_typevar_Cmd_3, _coconut_typevar_Resp_2]]  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unCommands,) = _coconut.data_field_getters(1)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)

    @_coconut_tco  #124 (line in Coconut source)
    def __mappend__(self, other: Commands[T.Any, T.Any]) -> Commands[_coconut_typevar_Cmd_3, _coconut_typevar_Resp_2]:  #124 (line in Coconut source)
        return _coconut_tail_call_of(Commands)([*self.unCommands, *other.unCommands])  #125 (line in Coconut source)


    @staticmethod  #127 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def __mempty__() -> Commands[T.Any, T.Any]:  #128 (line in Coconut source)
        return _coconut_tail_call_of(Commands)([])  #128 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unCommands',))  #128 (line in Coconut source)

def lengthCommands(cmds: Commands[T.Any, T.Any]) -> int:  #131 (line in Coconut source)
    """
    lengthCommands :: Commands cmd resp -> Int
    """  #134 (line in Coconut source)
    return len(cmds.unCommands)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lengthCommands)  #131 (line in Coconut source)


_coconut_typevar_Cmd_4 = _coconut.typing.TypeVar("_coconut_typevar_Cmd_4", infer_variance=True)  #139 (line in Coconut source)
_coconut_typevar_Resp_3 = _coconut.typing.TypeVar("_coconut_typevar_Resp_3", infer_variance=True)  #139 (line in Coconut source)
if TYPE_CHECKING:  #139 (line in Coconut source)
    class _coconut_data_fields_ParallelCommands(_coconut.typing.Tuple['Commands[_coconut_typevar_Cmd_4, _coconut_typevar_Resp_3]', '_coconut.typing.Sequence[_coconut.typing.Sequence[Commands[_coconut_typevar_Cmd_4, _coconut_typevar_Resp_3]]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Cmd_4, _coconut_typevar_Resp_3]):  #139 (line in Coconut source)
        __match_args__ = ('prefix', 'suffixes')  #139 (line in Coconut source)
        def __new__(cls,  #139 (line in Coconut source)
            prefix: 'Commands[_coconut_typevar_Cmd_4, _coconut_typevar_Resp_3]',  #140 (line in Coconut source)
            suffixes: '_coconut.typing.Sequence[_coconut.typing.Sequence[Commands[_coconut_typevar_Cmd_4, _coconut_typevar_Resp_3]]]'):  #141 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #139 (line in Coconut source)
        @_coconut.property  #139 (line in Coconut source)
        def prefix(self) -> 'Commands[_coconut_typevar_Cmd_4, _coconut_typevar_Resp_3]':  #139 (line in Coconut source)
            raise _coconut.NotImplementedError()  #139 (line in Coconut source)
        @_coconut.property  #139 (line in Coconut source)
        def suffixes(self) -> '_coconut.typing.Sequence[_coconut.typing.Sequence[Commands[_coconut_typevar_Cmd_4, _coconut_typevar_Resp_3]]]':  #139 (line in Coconut source)
            raise _coconut.NotImplementedError()  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    class _coconut_data_fields_ParallelCommands(_coconut.NamedTuple("ParallelCommands", [("prefix", 'Commands[_coconut_typevar_Cmd_4, _coconut_typevar_Resp_3]'), ("suffixes", '_coconut.typing.Sequence[_coconut.typing.Sequence[Commands[_coconut_typevar_Cmd_4, _coconut_typevar_Resp_3]]]')]), _coconut.typing.Generic[_coconut_typevar_Cmd_4, _coconut_typevar_Resp_3]):  #139 (line in Coconut source)
        __slots__ = ()  #139 (line in Coconut source)
@deriving(Read)  #138 (line in Coconut source)
class ParallelCommands(_coconut_data_fields_ParallelCommands[_coconut_typevar_Cmd_4, _coconut_typevar_Resp_3], _coconut.typing.Generic[_coconut_typevar_Cmd_4, _coconut_typevar_Resp_3]):  #139 (line in Coconut source)
    """
    data ParallelCommandsF t cmd resp = ParallelCommands
        {prefix :: Commands cmd resp, suffixes :: [t (Commands cmd resp)]}
    -- commands to do before, and then groups of commands, one for each thread, that are done at
    -- the same time. (Haskell also has a type of these for exactly two threads)
    """  #148 (line in Coconut source)


    __slots__ = ()  #139 (line in Coconut source)
    _coconut_is_data = True  #139 (line in Coconut source)
    __match_args__ = ('prefix', 'suffixes')  #139 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #139 (line in Coconut source)
    def __eq__(self, other):  #139 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #139 (line in Coconut source)
    def __hash__(self):  #139 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #139 (line in Coconut source)
    if not TYPE_CHECKING:  #139 (line in Coconut source)
        prefix: Commands[_coconut_typevar_Cmd_4, _coconut_typevar_Resp_3]  #139 (line in Coconut source)
        suffixes: _coconut.typing.Sequence[_coconut.typing.Sequence[Commands[_coconut_typevar_Cmd_4, _coconut_typevar_Resp_3]]]  #139 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #139 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #139 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #139 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #139 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #139 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #139 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefix, suffixes,) = _coconut.data_field_getters(2)  #139 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #139 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefix', 'suffixes'))  #139 (line in Coconut source)

def getUsedVars(x: T.Any) -> T.List[Var]:  #151 (line in Coconut source)
    """
    getUsedVars :: Rank2.Foldable f => f Symbolic -> [Var]
    """  #154 (line in Coconut source)
    return [r.ref.symbolicVar for r in references(x)]  # type: ignore  #155 (line in Coconut source)


# Results:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUsedVars)  #151 (line in Coconut source)


class _coconut_union_Reason(_coconut.union_base):  #161 (line in Coconut source)
    """
    data Reason
        = Ok | PreconditionFailed String | PostconditionFailed String | InvariantBroken String
        | ExceptionThrown String | MockSemanticsMismatch String
    """  #166 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    if TYPE_CHECKING:  #161 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Ok], _coconut.typing.Type[PreconditionFailed], _coconut.typing.Type[PostconditionFailed], _coconut.typing.Type[InvariantBroken], _coconut.typing.Type[ExceptionThrown], _coconut.typing.Type[MockSemanticsMismatch]], ...]]'  #161 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Reason]]'  #161 (line in Coconut source)
    else:  #161 (line in Coconut source)
        _coconut_union_variants = ('Ok', 'PreconditionFailed', 'PostconditionFailed', 'InvariantBroken', 'ExceptionThrown', 'MockSemanticsMismatch')  #161 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Reason = _coconut.class_named(_coconut_py_str('Reason'))(_coconut_union_Reason)  #161 (line in Coconut source)
class Ok(_coconut_union_Reason, _coconut.collections.namedtuple("Ok", ()), _coconut.union_variant):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ()  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)

class PreconditionFailed(_coconut_union_Reason, _coconut.NamedTuple("PreconditionFailed", [("problem", 'str')]), _coconut.union_variant):  #168 (line in Coconut source)
    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('problem',)  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        problem: str  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (problem,) = _coconut.data_field_getters(1)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('problem',))  #168 (line in Coconut source)
class PostconditionFailed(_coconut_union_Reason, _coconut.NamedTuple("PostconditionFailed", [("problem", 'str')]), _coconut.union_variant):  #169 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('problem',)  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        problem: str  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (problem,) = _coconut.data_field_getters(1)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('problem',))  #169 (line in Coconut source)
class InvariantBroken(_coconut_union_Reason, _coconut.NamedTuple("InvariantBroken", [("problem", 'str')]), _coconut.union_variant):  #170 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('problem',)  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        problem: str  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (problem,) = _coconut.data_field_getters(1)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('problem',))  #170 (line in Coconut source)
class ExceptionThrown(_coconut_union_Reason, _coconut.NamedTuple("ExceptionThrown", [("problem", 'str')]), _coconut.union_variant):  #171 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('problem',)  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        problem: str  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (problem,) = _coconut.data_field_getters(1)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('problem',))  #171 (line in Coconut source)
class MockSemanticsMismatch(_coconut_union_Reason, _coconut.NamedTuple("MockSemanticsMismatch", [("problem", 'str')]), _coconut.union_variant):  #172 (line in Coconut source)
    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ('problem',)  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        problem: str  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (problem,) = _coconut.data_field_getters(1)  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('problem',))  #172 (line in Coconut source)


if TYPE_CHECKING:  #161 (line in Coconut source)
    Reason: _coconut.typing.TypeAlias = Ok | PreconditionFailed | PostconditionFailed | InvariantBroken | ExceptionThrown | MockSemanticsMismatch  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    _coconut_union_Reason.__union_variants__ = (Ok, PreconditionFailed, PostconditionFailed, InvariantBroken, ExceptionThrown, MockSemanticsMismatch)  #161 (line in Coconut source)
    _coconut_union_Reason.__union__ = _coconut_union_Reason  #161 (line in Coconut source)
    Reason = _coconut_union_Reason  #161 (line in Coconut source)

def isOK(reason: Reason) -> bool:  #175 (line in Coconut source)
    """
    isOK :: Reason -> Bool
    """  #178 (line in Coconut source)
    return (_coconut.isinstance)(reason, Ok)  #179 (line in Coconut source)


# What symbolic references stand for:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isOK)  #175 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    Environment = _coconut.TypeAliasType("Environment", 'T.Mapping[Var, T.Any]')  # type: _coconut.typing.TypeAlias  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    Environment = _coconut_type_alias('Environment', 'T.Mapping[Var, T.Any]', _coconut.globals())  #185 (line in Coconut source)



@deriving(Ord)  #188 (line in Coconut source)
class EnvironmentValueNotFound(_coconut.NamedTuple("EnvironmentValueNotFound", [("missing", 'Var')])):  #189 (line in Coconut source)
    """
    data EnvironmentError = EnvironmentValueNotFound Var | …
    -- (Haskell's other error is for a value of the wrong type)
    """  #193 (line in Coconut source)


    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ('missing',)  #189 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        missing: Var  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (missing,) = _coconut.data_field_getters(1)  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('missing',))  #189 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def reify(env: Environment, x: T.Any) -> Either[EnvironmentValueNotFound, T.Any]:  #196 (line in Coconut source)
    """
    reify ::
        Rank2.Traversable t => Environment -> t Symbolic -> Either EnvironmentError (t Concrete)
    """  #200 (line in Coconut source)
    if references(x):  #201 (line in Coconut source)
        return _coconut_tail_call_of(traverse)(_coconut_partial(_reified, env), x)  #201 (line in Coconut source)
    return _coconut_tail_call_of(Right)(x)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reify)  #196 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def _reified(  #204 (line in Coconut source)
    env: Environment,  #205 (line in Coconut source)
    r: Symbolic  #206 (line in Coconut source)
    ) -> Either[EnvironmentValueNotFound, Concrete[T.Any]]:  #207 (line in Coconut source)
    if r.symbolicVar in env:  #208 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Concrete(env[r.symbolicVar]))  #208 (line in Coconut source)
    return _coconut_tail_call_of(Left)(EnvironmentValueNotFound(r.symbolicVar))  #209 (line in Coconut source)


# What happened:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reified)  #204 (line in Coconut source)


@deriving(Ord, Read)  #216 (line in Coconut source)
class Pid(_coconut.NamedTuple("Pid", [("unPid", 'int')])):  #217 (line in Coconut source)
    """
    newtype Pid = Pid {unPid :: Int}
    -- a thread: 0 does the commands before the others, which go up from 1
    """  #221 (line in Coconut source)


    __slots__ = ()  #217 (line in Coconut source)
    _coconut_is_data = True  #217 (line in Coconut source)
    __match_args__ = ('unPid',)  #217 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #217 (line in Coconut source)
    def __eq__(self, other):  #217 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #217 (line in Coconut source)
    def __hash__(self):  #217 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        unPid: int  #217 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #217 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #217 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #217 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #217 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #217 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unPid,) = _coconut.data_field_getters(1)  #217 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #217 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unPid',))  #217 (line in Coconut source)

_coconut_typevar_Cmd_5 = _coconut.typing.TypeVar("_coconut_typevar_Cmd_5", infer_variance=True)  #224 (line in Coconut source)
_coconut_typevar_Resp_4 = _coconut.typing.TypeVar("_coconut_typevar_Resp_4", infer_variance=True)  #224 (line in Coconut source)
class _coconut_union_HistoryEvent(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_Cmd_5, _coconut_typevar_Resp_4]):  #224 (line in Coconut source)
    """
    data HistoryEvent cmd resp
        = Invocation (cmd Concrete) (Set Var) | Response (resp Concrete) | Exception String
    """  #228 (line in Coconut source)
    __slots__ = ()  #224 (line in Coconut source)
    if TYPE_CHECKING:  #224 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_HistoryEvent[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #224 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HistoryEvent[_coconut.typing.Any, _coconut.typing.Any]]]'  #224 (line in Coconut source)
    else:  #224 (line in Coconut source)
        _coconut_union_variants = ('Invocation', 'Response', 'Exception')  #224 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_HistoryEvent = _coconut.class_named(_coconut_py_str('HistoryEvent'))(_coconut_union_HistoryEvent)  #224 (line in Coconut source)
if TYPE_CHECKING:  #229 (line in Coconut source)
    class _coconut_data_fields_Invocation(_coconut.typing.Tuple['_coconut_typevar_Cmd_5', '_coconut.typing.Sequence[Var]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Cmd_5, _coconut_typevar_Resp_4]):  #229 (line in Coconut source)
        __match_args__ = ('invoked', 'references')  #229 (line in Coconut source)
        def __new__(cls, invoked: '_coconut_typevar_Cmd_5', references: '_coconut.typing.Sequence[Var]') -> 'Invocation[_coconut_typevar_Cmd_5, _coconut.typing.Any]':  #229 (line in Coconut source)
            raise _coconut.NotImplementedError()  #229 (line in Coconut source)
        @_coconut.property  #229 (line in Coconut source)
        def invoked(self) -> '_coconut_typevar_Cmd_5':  #229 (line in Coconut source)
            raise _coconut.NotImplementedError()  #229 (line in Coconut source)
        @_coconut.property  #229 (line in Coconut source)
        def references(self) -> '_coconut.typing.Sequence[Var]':  #229 (line in Coconut source)
            raise _coconut.NotImplementedError()  #229 (line in Coconut source)
else:  #229 (line in Coconut source)
    class _coconut_data_fields_Invocation(_coconut.NamedTuple("Invocation", [("invoked", '_coconut_typevar_Cmd_5'), ("references", '_coconut.typing.Sequence[Var]')]), _coconut.typing.Generic[_coconut_typevar_Cmd_5, _coconut_typevar_Resp_4]):  #229 (line in Coconut source)
        __slots__ = ()  #229 (line in Coconut source)
class Invocation(_coconut_union_HistoryEvent[_coconut_typevar_Cmd_5, _coconut_typevar_Resp_4], _coconut_data_fields_Invocation[_coconut_typevar_Cmd_5, _coconut_typevar_Resp_4], _coconut.union_variant):  #229 (line in Coconut source)
    __slots__ = ()  #229 (line in Coconut source)
    _coconut_is_data = True  #229 (line in Coconut source)
    __match_args__ = ('invoked', 'references')  #229 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #229 (line in Coconut source)
    def __eq__(self, other):  #229 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #229 (line in Coconut source)
    def __hash__(self):  #229 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #229 (line in Coconut source)
    if not TYPE_CHECKING:  #229 (line in Coconut source)
        invoked: _coconut_typevar_Cmd_5  #229 (line in Coconut source)
        references: _coconut.typing.Sequence[Var]  #229 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #229 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #229 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #229 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #229 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #229 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #229 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (invoked, references,) = _coconut.data_field_getters(2)  #229 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #229 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('invoked', 'references'))  #229 (line in Coconut source)
if TYPE_CHECKING:  #230 (line in Coconut source)
    class _coconut_data_fields_Response(_coconut.typing.Tuple['_coconut_typevar_Resp_4'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Cmd_5, _coconut_typevar_Resp_4]):  #230 (line in Coconut source)
        __match_args__ = ('returned',)  #230 (line in Coconut source)
        def __new__(cls, returned: '_coconut_typevar_Resp_4') -> 'Response[_coconut.typing.Any, _coconut_typevar_Resp_4]':  #230 (line in Coconut source)
            raise _coconut.NotImplementedError()  #230 (line in Coconut source)
        @_coconut.property  #230 (line in Coconut source)
        def returned(self) -> '_coconut_typevar_Resp_4':  #230 (line in Coconut source)
            raise _coconut.NotImplementedError()  #230 (line in Coconut source)
else:  #230 (line in Coconut source)
    class _coconut_data_fields_Response(_coconut.NamedTuple("Response", [("returned", '_coconut_typevar_Resp_4')]), _coconut.typing.Generic[_coconut_typevar_Cmd_5, _coconut_typevar_Resp_4]):  #230 (line in Coconut source)
        __slots__ = ()  #230 (line in Coconut source)
class Response(_coconut_union_HistoryEvent[_coconut_typevar_Cmd_5, _coconut_typevar_Resp_4], _coconut_data_fields_Response[_coconut_typevar_Cmd_5, _coconut_typevar_Resp_4], _coconut.union_variant):  #230 (line in Coconut source)
    __slots__ = ()  #230 (line in Coconut source)
    _coconut_is_data = True  #230 (line in Coconut source)
    __match_args__ = ('returned',)  #230 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #230 (line in Coconut source)
    def __eq__(self, other):  #230 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #230 (line in Coconut source)
    def __hash__(self):  #230 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #230 (line in Coconut source)
    if not TYPE_CHECKING:  #230 (line in Coconut source)
        returned: _coconut_typevar_Resp_4  #230 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #230 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #230 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #230 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #230 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #230 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #230 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (returned,) = _coconut.data_field_getters(1)  #230 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #230 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('returned',))  #230 (line in Coconut source)
if TYPE_CHECKING:  #231 (line in Coconut source)
    class _coconut_data_fields_Exception(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Cmd_5, _coconut_typevar_Resp_4]):  #231 (line in Coconut source)
        __match_args__ = ('thrown',)  #231 (line in Coconut source)
        def __new__(cls, thrown: 'str') -> 'Exception[_coconut.typing.Any, _coconut.typing.Any]':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
        @_coconut.property  #231 (line in Coconut source)
        def thrown(self) -> 'str':  #231 (line in Coconut source)
            raise _coconut.NotImplementedError()  #231 (line in Coconut source)
else:  #231 (line in Coconut source)
    class _coconut_data_fields_Exception(_coconut.NamedTuple("Exception", [("thrown", 'str')]), _coconut.typing.Generic[_coconut_typevar_Cmd_5, _coconut_typevar_Resp_4]):  #231 (line in Coconut source)
        __slots__ = ()  #231 (line in Coconut source)
class Exception(_coconut_union_HistoryEvent[_coconut_typevar_Cmd_5, _coconut_typevar_Resp_4], _coconut_data_fields_Exception[_coconut_typevar_Cmd_5, _coconut_typevar_Resp_4], _coconut.union_variant):  #231 (line in Coconut source)
    __slots__ = ()  #231 (line in Coconut source)
    _coconut_is_data = True  #231 (line in Coconut source)
    __match_args__ = ('thrown',)  #231 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #231 (line in Coconut source)
    def __eq__(self, other):  #231 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #231 (line in Coconut source)
    def __hash__(self):  #231 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #231 (line in Coconut source)
    if not TYPE_CHECKING:  #231 (line in Coconut source)
        thrown: str  #231 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #231 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #231 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #231 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #231 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #231 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #231 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thrown,) = _coconut.data_field_getters(1)  #231 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #231 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thrown',))  #231 (line in Coconut source)


if TYPE_CHECKING:  #224 (line in Coconut source)
    HistoryEvent: _coconut.typing.TypeAlias = _coconut.typing.Union[Invocation[_coconut_typevar_Cmd_5, _coconut_typevar_Resp_4], Response[_coconut_typevar_Cmd_5, _coconut_typevar_Resp_4], Exception[_coconut_typevar_Cmd_5, _coconut_typevar_Resp_4]]  #224 (line in Coconut source)
else:  #224 (line in Coconut source)
    _coconut_union_HistoryEvent.__union_variants__ = (Invocation, Response, Exception)  #224 (line in Coconut source)
    _coconut_union_HistoryEvent.__union__ = _coconut_union_HistoryEvent  #224 (line in Coconut source)
    HistoryEvent = _coconut_union_HistoryEvent  #224 (line in Coconut source)

_coconut_typevar_Cmd_6 = _coconut.typing.TypeVar("_coconut_typevar_Cmd_6", infer_variance=True)  #234 (line in Coconut source)
_coconut_typevar_Resp_5 = _coconut.typing.TypeVar("_coconut_typevar_Resp_5", infer_variance=True)  #234 (line in Coconut source)
if TYPE_CHECKING:  #234 (line in Coconut source)
    _Event = _coconut.TypeAliasType("_Event", '(_coconut.typing.Tuple[Pid, HistoryEvent[_coconut_typevar_Cmd_6, _coconut_typevar_Resp_5]])', type_params=(_coconut_typevar_Cmd_6, _coconut_typevar_Resp_5,))  # type: _coconut.typing.TypeAlias  #234 (line in Coconut source)
else:  #234 (line in Coconut source)
    _Event = _coconut_type_alias('_Event', '(_coconut.typing.Tuple[Pid, HistoryEvent[_coconut_typevar_Cmd_6, _coconut_typevar_Resp_5]])', _coconut.globals(), None, None, (_coconut_typevar_Cmd_6, _coconut_typevar_Resp_5,))  #234 (line in Coconut source)



_coconut_typevar_Cmd_7 = _coconut.typing.TypeVar("_coconut_typevar_Cmd_7", infer_variance=True)  #237 (line in Coconut source)
_coconut_typevar_Resp_6 = _coconut.typing.TypeVar("_coconut_typevar_Resp_6", infer_variance=True)  #237 (line in Coconut source)
if TYPE_CHECKING:  #237 (line in Coconut source)
    class _coconut_data_fields_History(_coconut.typing.Tuple['_coconut.typing.Sequence[_Event[_coconut_typevar_Cmd_7, _coconut_typevar_Resp_6]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Cmd_7, _coconut_typevar_Resp_6]):  #237 (line in Coconut source)
        __match_args__ = ('unHistory',)  #237 (line in Coconut source)
        def __new__(cls, unHistory: '_coconut.typing.Sequence[_Event[_coconut_typevar_Cmd_7, _coconut_typevar_Resp_6]]'):  #237 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #237 (line in Coconut source)
        @_coconut.property  #237 (line in Coconut source)
        def unHistory(self) -> '_coconut.typing.Sequence[_Event[_coconut_typevar_Cmd_7, _coconut_typevar_Resp_6]]':  #237 (line in Coconut source)
            raise _coconut.NotImplementedError()  #237 (line in Coconut source)
else:  #237 (line in Coconut source)
    class _coconut_data_fields_History(_coconut.NamedTuple("History", [("unHistory", '_coconut.typing.Sequence[_Event[_coconut_typevar_Cmd_7, _coconut_typevar_Resp_6]]')]), _coconut.typing.Generic[_coconut_typevar_Cmd_7, _coconut_typevar_Resp_6]):  #237 (line in Coconut source)
        __slots__ = ()  #237 (line in Coconut source)
class History(_coconut_data_fields_History[_coconut_typevar_Cmd_7, _coconut_typevar_Resp_6], _coconut.typing.Generic[_coconut_typevar_Cmd_7, _coconut_typevar_Resp_6]):  #237 (line in Coconut source)
    """
    newtype History cmd resp = History {unHistory :: [(Pid, HistoryEvent cmd resp)]}
    """  #240 (line in Coconut source)


    __slots__ = ()  #237 (line in Coconut source)
    _coconut_is_data = True  #237 (line in Coconut source)
    __match_args__ = ('unHistory',)  #237 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #237 (line in Coconut source)
    def __eq__(self, other):  #237 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #237 (line in Coconut source)
    def __hash__(self):  #237 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #237 (line in Coconut source)
    if not TYPE_CHECKING:  #237 (line in Coconut source)
        unHistory: _coconut.typing.Sequence[_Event[_coconut_typevar_Cmd_7, _coconut_typevar_Resp_6]]  #237 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #237 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #237 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #237 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #237 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #237 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #237 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unHistory,) = _coconut.data_field_getters(1)  #237 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #237 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unHistory',))  #237 (line in Coconut source)

_coconut_typevar_Cmd_8 = _coconut.typing.TypeVar("_coconut_typevar_Cmd_8", infer_variance=True)  #243 (line in Coconut source)
_coconut_typevar_Resp_7 = _coconut.typing.TypeVar("_coconut_typevar_Resp_7", infer_variance=True)  #243 (line in Coconut source)
class _coconut_union_Operation(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_Cmd_8, _coconut_typevar_Resp_7]):  #243 (line in Coconut source)
    """
    data Operation cmd resp
        = Operation (cmd Concrete) (resp Concrete) Pid | Crash (cmd Concrete) String Pid
    """  #247 (line in Coconut source)
    __slots__ = ()  #243 (line in Coconut source)
    if TYPE_CHECKING:  #243 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Operation[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #243 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Operation[_coconut.typing.Any, _coconut.typing.Any]]]'  #243 (line in Coconut source)
    else:  #243 (line in Coconut source)
        _coconut_union_variants = ('Done', 'Crash')  #243 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Operation = _coconut.class_named(_coconut_py_str('Operation'))(_coconut_union_Operation)  #243 (line in Coconut source)
if TYPE_CHECKING:  #248 (line in Coconut source)
    class _coconut_data_fields_Done(_coconut.typing.Tuple['_coconut_typevar_Cmd_8', '_coconut_typevar_Resp_7', 'Pid'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Cmd_8, _coconut_typevar_Resp_7]):  #248 (line in Coconut source)
        __match_args__ = ('command', 'response', 'thread')  #248 (line in Coconut source)
        def __new__(cls, command: '_coconut_typevar_Cmd_8', response: '_coconut_typevar_Resp_7', thread: 'Pid'):  #248 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #248 (line in Coconut source)
        @_coconut.property  #248 (line in Coconut source)
        def command(self) -> '_coconut_typevar_Cmd_8':  #248 (line in Coconut source)
            raise _coconut.NotImplementedError()  #248 (line in Coconut source)
        @_coconut.property  #248 (line in Coconut source)
        def response(self) -> '_coconut_typevar_Resp_7':  #248 (line in Coconut source)
            raise _coconut.NotImplementedError()  #248 (line in Coconut source)
        @_coconut.property  #248 (line in Coconut source)
        def thread(self) -> 'Pid':  #248 (line in Coconut source)
            raise _coconut.NotImplementedError()  #248 (line in Coconut source)
else:  #248 (line in Coconut source)
    class _coconut_data_fields_Done(_coconut.NamedTuple("Done", [("command", '_coconut_typevar_Cmd_8'), ("response", '_coconut_typevar_Resp_7'), ("thread", 'Pid')]), _coconut.typing.Generic[_coconut_typevar_Cmd_8, _coconut_typevar_Resp_7]):  #248 (line in Coconut source)
        __slots__ = ()  #248 (line in Coconut source)
class Done(_coconut_union_Operation[_coconut_typevar_Cmd_8, _coconut_typevar_Resp_7], _coconut_data_fields_Done[_coconut_typevar_Cmd_8, _coconut_typevar_Resp_7], _coconut.union_variant):  #248 (line in Coconut source)
    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ('command', 'response', 'thread')  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        command: _coconut_typevar_Cmd_8  #248 (line in Coconut source)
        response: _coconut_typevar_Resp_7  #248 (line in Coconut source)
        thread: Pid  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #248 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (command, response, thread,) = _coconut.data_field_getters(3)  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('command', 'response', 'thread'))  #248 (line in Coconut source)
if TYPE_CHECKING:  #249 (line in Coconut source)
    class _coconut_data_fields_Crash(_coconut.typing.Tuple['_coconut_typevar_Cmd_8', 'str', 'Pid'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Cmd_8, _coconut_typevar_Resp_7]):  #249 (line in Coconut source)
        __match_args__ = ('command', 'problem', 'thread')  #249 (line in Coconut source)
        def __new__(cls, command: '_coconut_typevar_Cmd_8', problem: 'str', thread: 'Pid') -> 'Crash[_coconut_typevar_Cmd_8, _coconut.typing.Any]':  #249 (line in Coconut source)
            raise _coconut.NotImplementedError()  #249 (line in Coconut source)
        @_coconut.property  #249 (line in Coconut source)
        def command(self) -> '_coconut_typevar_Cmd_8':  #249 (line in Coconut source)
            raise _coconut.NotImplementedError()  #249 (line in Coconut source)
        @_coconut.property  #249 (line in Coconut source)
        def problem(self) -> 'str':  #249 (line in Coconut source)
            raise _coconut.NotImplementedError()  #249 (line in Coconut source)
        @_coconut.property  #249 (line in Coconut source)
        def thread(self) -> 'Pid':  #249 (line in Coconut source)
            raise _coconut.NotImplementedError()  #249 (line in Coconut source)
else:  #249 (line in Coconut source)
    class _coconut_data_fields_Crash(_coconut.NamedTuple("Crash", [("command", '_coconut_typevar_Cmd_8'), ("problem", 'str'), ("thread", 'Pid')]), _coconut.typing.Generic[_coconut_typevar_Cmd_8, _coconut_typevar_Resp_7]):  #249 (line in Coconut source)
        __slots__ = ()  #249 (line in Coconut source)
class Crash(_coconut_union_Operation[_coconut_typevar_Cmd_8, _coconut_typevar_Resp_7], _coconut_data_fields_Crash[_coconut_typevar_Cmd_8, _coconut_typevar_Resp_7], _coconut.union_variant):  #249 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ('command', 'problem', 'thread')  #249 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #249 (line in Coconut source)
    def __eq__(self, other):  #249 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #249 (line in Coconut source)
    def __hash__(self):  #249 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        command: _coconut_typevar_Cmd_8  #249 (line in Coconut source)
        problem: str  #249 (line in Coconut source)
        thread: Pid  #249 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #249 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #249 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #249 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #249 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #249 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #249 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (command, problem, thread,) = _coconut.data_field_getters(3)  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('command', 'problem', 'thread'))  #249 (line in Coconut source)


if TYPE_CHECKING:  #243 (line in Coconut source)
    Operation: _coconut.typing.TypeAlias = _coconut.typing.Union[Done[_coconut_typevar_Cmd_8, _coconut_typevar_Resp_7], Crash[_coconut_typevar_Cmd_8, _coconut_typevar_Resp_7]]  #243 (line in Coconut source)
else:  #243 (line in Coconut source)
    _coconut_union_Operation.__union_variants__ = (Done, Crash)  #243 (line in Coconut source)
    _coconut_union_Operation.__union__ = _coconut_union_Operation  #243 (line in Coconut source)
    Operation = _coconut_union_Operation  #243 (line in Coconut source)

if TYPE_CHECKING:  #252 (line in Coconut source)
    def makeOperations(events: _coconut.typing.Sequence[T.Any]) -> T.List[Operation[T.Any, T.Any]]:  #252 (line in Coconut source)
        """
    makeOperations :: [(Pid, HistoryEvent cmd resp)] -> [Operation cmd resp]
    -- each command with what came of it, for a history in which only one runs at a time
    """  #252 (line in Coconut source)

        return [_operation(pid, *pair) for (pid, *pair) in (  #258 (line in Coconut source)
            (before[0], before[1], after[1]) for before, after in groupsof(2, events))]  #259 (line in Coconut source)


else:  #252 (line in Coconut source)
    @_coconut_match_params('0 events', {"events": '_coconut.typing.Sequence[T.Any]', "return": 'T.List[Operation[T.Any, T.Any]]'})  #252 (line in Coconut source)
    def makeOperations(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #252 (line in Coconut source)
        """
    makeOperations :: [(Pid, HistoryEvent cmd resp)] -> [Operation cmd resp]
    -- each command with what came of it, for a history in which only one runs at a time
    """  #252 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #252 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #252 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #252 (line in Coconut source)
        if not _coconut_match_check_0:  #258 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("events" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("events")  #258 (line in Coconut source)
                _coconut_match_set_name_events = _coconut_match_temp_0  #258 (line in Coconut source)
                if not _coconut_match_kwargs:  #258 (line in Coconut source)
                    _coconut_match_check_0 = True  #258 (line in Coconut source)
            if _coconut_match_check_0:  #258 (line in Coconut source)
                events = _coconut_match_set_name_events  #258 (line in Coconut source)

                return [_operation(pid, *pair) for (pid, *pair) in (  #258 (line in Coconut source)
                    (before[0], before[1], after[1]) for before, after in groupsof(2, events))]  #259 (line in Coconut source)



        if _coconut_match_check_0 is False:  #252 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def makeOperations', _coconut_match_args, _coconut_match_kwargs)  #252 (line in Coconut source)




if TYPE_CHECKING:  #263 (line in Coconut source)
    @_coconut_tco  #263 (line in Coconut source)
    def _operation(pid: Pid, before: HistoryEvent[T.Any, T.Any], after: HistoryEvent[T.Any, T.Any]) -> Operation[T.Any, T.Any]:  #263 (line in Coconut source)

        _coconut_case_item_0 = before  #269 (line in Coconut source)
        _coconut_case_item_1 = after  #269 (line in Coconut source)
        if _coconut.bool():  #269 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Invocation)  #269 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Response)  #269 (line in Coconut source)
            _coconut_case_cmd_0 = _coconut_case_item_0.invoked  #269 (line in Coconut source)
            resp = _coconut_case_item_1.returned  #269 (line in Coconut source)
            return Done(_coconut_case_cmd_0, resp, pid)  #269 (line in Coconut source)
        _coconut_case_item_2 = before  #270 (line in Coconut source)
        _coconut_case_item_3 = after  #270 (line in Coconut source)
        if _coconut.bool():  #270 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Invocation)  #270 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Exception)  #270 (line in Coconut source)
            _coconut_case_cmd_1 = _coconut_case_item_2.invoked  #270 (line in Coconut source)
            problem = _coconut_case_item_3.thrown  #270 (line in Coconut source)
            return Crash(_coconut_case_cmd_1, problem, pid)  #270 (line in Coconut source)
        return error("makeOperations: the commands overlap")  #271 (line in Coconut source)


else:  #263 (line in Coconut source)
    @_coconut_tco  #263 (line in Coconut source)
    @_coconut_match_params('3 pid, before, after', {"pid": 'Pid', "before": 'HistoryEvent[T.Any, T.Any]', "after": 'HistoryEvent[T.Any, T.Any]', "return": 'Operation[T.Any, T.Any]'})  #263 (line in Coconut source)
    def _operation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #263 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #263 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #263 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #263 (line in Coconut source)
        if not _coconut_match_check_1:  #269 (line in Coconut source)
            if not TYPE_CHECKING:  #269 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Invocation)) if _coconut_match_args_len == 3 else False  #269 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #269 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pid" not in _coconut_match_kwargs):  #269 (line in Coconut source)
                    _coconut_match_set_name_pid = _coconut_match_args[0]  #269 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #269 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2]  #269 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, Invocation))) and (_coconut.isinstance(_coconut_match_temp_2, Response)):  #269 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Invocation and _coconut.len(_coconut_match_temp_1) == 2 else _coconut_match_data_fields(_coconut_match_temp_1, Invocation, 'Invocation', 2)  #269 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Response and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Response, 'Response', 1)  #269 (line in Coconut source)
                        if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_4 is not None):  #269 (line in Coconut source)
                            _coconut_match_set_name_cmd = _coconut_match_temp_3[0]  #269 (line in Coconut source)
                            _coconut_match_set_name_resp = _coconut_match_temp_4[0]  #269 (line in Coconut source)
                            if not _coconut_match_kwargs:  #269 (line in Coconut source)
                                _coconut_match_check_1 = True  #269 (line in Coconut source)
                if _coconut_match_check_1:  #269 (line in Coconut source)
                    pid = _coconut_match_set_name_pid  #269 (line in Coconut source)
                    cmd = _coconut_match_set_name_cmd  #269 (line in Coconut source)
                    resp = _coconut_match_set_name_resp  #269 (line in Coconut source)

                    return Done(cmd, resp, pid)  #269 (line in Coconut source)

        if not _coconut_match_check_1:  #270 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #270 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pid" not in _coconut_match_kwargs):  #270 (line in Coconut source)
                    _coconut_match_set_name_pid = _coconut_match_args[0]  #270 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #270 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #270 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, Invocation))) and (_coconut.isinstance(_coconut_match_temp_6, Exception if TYPE_CHECKING or _coconut_type(Exception) is _coconut_type else _coconut_checkable(Exception))):  #270 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Invocation and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, Invocation, 'Invocation', 2)  #270 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Exception and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Exception, 'Exception', 1)  #270 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #270 (line in Coconut source)
                            _coconut_match_set_name_cmd = _coconut_match_temp_7[0]  #270 (line in Coconut source)
                            _coconut_match_set_name_problem = _coconut_match_temp_8[0]  #270 (line in Coconut source)
                            if not _coconut_match_kwargs:  #270 (line in Coconut source)
                                _coconut_match_check_1 = True  #270 (line in Coconut source)
                if _coconut_match_check_1:  #270 (line in Coconut source)
                    pid = _coconut_match_set_name_pid  #270 (line in Coconut source)
                    cmd = _coconut_match_set_name_cmd  #270 (line in Coconut source)
                    problem = _coconut_match_set_name_problem  #270 (line in Coconut source)

                    return Crash(cmd, problem, pid)  #270 (line in Coconut source)

        if not _coconut_match_check_1:  #271 (line in Coconut source)
            if _coconut_match_args_len == 3:  #271 (line in Coconut source)
                if not _coconut_match_kwargs:  #271 (line in Coconut source)
                    _coconut_match_check_1 = True  #271 (line in Coconut source)
            if _coconut_match_check_1:  #271 (line in Coconut source)

                return _coconut_tail_call_of(error)("makeOperations: the commands overlap")  #271 (line in Coconut source)



        if _coconut_match_check_1 is False:  #263 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _operation', _coconut_match_args, _coconut_match_kwargs)  #263 (line in Coconut source)




def interleavings(events: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Iterable[Node[Operation[T.Any, T.Any]]]:  #274 (line in Coconut source)
    """
    interleavings :: [(Pid, HistoryEvent cmd resp)] -> Forest (Operation cmd resp)
    -- the orders that commands could have been done in, one at a time: each command was
    -- done sometime between when it was called and when it returned
    """  #279 (line in Coconut source)
    return (  #280 (line in Coconut source)
        (map)(_interleaved,  #283 (line in Coconut source)
        (_next_operations)(  #282 (line in Coconut source)
        list(events))))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleavings)  #274 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _interleaved(  #287 (line in Coconut source)
    found: (_coconut.typing.Tuple[Operation[T.Any, T.Any], T.List[T.Any]])  #288 (line in Coconut source)
    ) -> Node[Operation[T.Any, T.Any]]:  #289 (line in Coconut source)
    # (a forest is only worked out when it's gone through, since there can be very many orders)
    return _coconut_tail_call_of(Node)(found[0], T.cast(T.Any, map(_interleaved, _Lazily(found[1]))))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interleaved)  #287 (line in Coconut source)


class _Lazily():  #294 (line in Coconut source)
    """An iterable of _next_operations, which are found each time that it's gone through."""  #295 (line in Coconut source)

    def __init__(self, events: T.List[T.Any]) -> None:  #297 (line in Coconut source)
        self.events = events  # NOQA (setting a field)  #298 (line in Coconut source)


    def __iter__(self) -> T.Iterator[T.Any]:  #300 (line in Coconut source)
        return iter(_next_operations(self.events))  #300 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #300 (line in Coconut source)

def _next_operations(  #303 (line in Coconut source)
    events: T.List[T.Any]  #304 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[Operation[T.Any, T.Any], T.List[T.Any]])]:  #305 (line in Coconut source)
    """What could have been done first, each with the other events."""  #306 (line in Coconut source)
    return [(  #307 (line in Coconut source)
            Done(called.invoked, events[j][1].returned, pid),  #309 (line in Coconut source)
            [event for k, event in enumerate(events) if k not in (i, j)])  #310 (line in Coconut source)
        for i, (pid, called) in enumerate(  #312 (line in Coconut source)
            (takewhile)(_coconut_base_compose(_coconut.operator.itemgetter((1)), ((_coconut_complex_partial(isinstance, {1: Invocation}, 2, ())), 0, False)), events))  #313 (line in Coconut source)
        for j in _response_to(pid, events)]  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_operations)  #303 (line in Coconut source)


def _response_to(pid: Pid, events: T.List[T.Any]) -> T.List[int]:  #319 (line in Coconut source)
    """Where the next response in a thread is, if there is one."""  #320 (line in Coconut source)
    return [  #321 (line in Coconut source)
        j for j, (other, event) in enumerate(events)  #322 (line in Coconut source)
        if other == pid and (_coconut.isinstance)(event, Response)  #323 (line in Coconut source)
        ][:1]  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_response_to)  #319 (line in Coconut source)


if TYPE_CHECKING:  #327 (line in Coconut source)
    @_coconut_tco  #327 (line in Coconut source)
    def operationsPath(forest: _coconut.typing.Iterable[Node[T.Any]], path: T.List[T.Any]=_coconut.typing.cast(_coconut.typing.Any, ...)) -> T.List[T.Any]:  #327 (line in Coconut source)
        """
    operationsPath :: Forest (Operation cmd resp) -> [Operation cmd resp]
    -- the first of the orders
    """  #327 (line in Coconut source)

        first = next(iter(forest), None)  #334 (line in Coconut source)
        return (  #335 (line in Coconut source)
            path  #336 (line in Coconut source)
            if first is None  #337 (line in Coconut source)
            else operationsPath(first.subForest, path + [first.rootLabel,]))  #338 (line in Coconut source)


else:  #327 (line in Coconut source)
    @_coconut_tco  #327 (line in Coconut source)
    @_coconut_match_params('0 forest, path=...', {"forest": '_coconut.typing.Iterable[Node[T.Any]]', "path": 'T.List[T.Any]', "return": 'T.List[T.Any]'})  #327 (line in Coconut source)
    def operationsPath(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)
        """
    operationsPath :: Forest (Operation cmd resp) -> [Operation cmd resp]
    -- the first of the orders
    """  #327 (line in Coconut source)
        while True:  #327 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #327 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
            if not _coconut_match_check_2:  #333 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("forest" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "path" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("forest")  #333 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path") if "path" in _coconut_match_kwargs else _coconut_sentinel  #333 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_match_temp_9  #333 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_match_temp_10 is _coconut_sentinel:  #333 (line in Coconut source)
                        _coconut_match_temp_10 = []  #333 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_10  #333 (line in Coconut source)
                    if not _coconut_match_kwargs:  #333 (line in Coconut source)
                        _coconut_match_check_2 = True  #333 (line in Coconut source)
                if _coconut_match_check_2:  #333 (line in Coconut source)
                    forest = _coconut_match_set_name_forest  #333 (line in Coconut source)
                    path = _coconut_match_set_name_path  #333 (line in Coconut source)

                    first = next(iter(forest), None)  #334 (line in Coconut source)
                    if first is None:  #337 (line in Coconut source)
                        return path  #337 (line in Coconut source)
                    try:  #338 (line in Coconut source)
                        _coconut_tre_check_0 = operationsPath is _coconut_recursive_func_0  #338 (line in Coconut source)
                    except _coconut.NameError:  #338 (line in Coconut source)
                        _coconut_tre_check_0 = False  #338 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #338 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #335 (line in Coconut source)
                            first.subForest, path + [first.rootLabel,],), {}  #338 (line in Coconut source)
                        continue  #335 (line in Coconut source)
                    else:  #338 (line in Coconut source)
                        return _coconut_tail_call_of(operationsPath)(first.subForest, path + [first.rootLabel,])  #338 (line in Coconut source)




            if _coconut_match_check_2 is False:  #327 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def operationsPath', _coconut_match_args, _coconut_match_kwargs)  #327 (line in Coconut source)
            return None  #327 (line in Coconut source)

    _coconut_recursive_func_0 = operationsPath  #327 (line in Coconut source)



def completeHistory(  #342 (line in Coconut source)
    complete: _coconut.typing.Callable[[T.Any], T.Any],  #343 (line in Coconut source)
    hist: History[T.Any, T.Any]  #344 (line in Coconut source)
    ) -> History[T.Any, T.Any]:  #345 (line in Coconut source)
    """
    completeHistory :: (cmd Concrete -> resp Concrete) -> History cmd resp -> History cmd resp
    -- with responses, at the end, for the commands that raised exceptions
    """  #349 (line in Coconut source)
    _coconut_where_events_0 = list(hist.unHistory)  #356 (line in Coconut source)


    return History([*_coconut_where_events_0, *(  #350 (line in Coconut source)
        (pid, Response(complete(called[-1].invoked)))  #351 (line in Coconut source)
        for i, (pid, event) in enumerate(_coconut_where_events_0) if  #352 (line in Coconut source)
        (isinstance)(event, Exception)  #353 (line in Coconut source)
        for called in (T.cast(T.Any, [e for other, e in _coconut_where_events_0[:i] if other == pid]),))])  #354 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(completeHistory)  #342 (line in Coconut source)


def mkModel(  #359 (line in Coconut source)
    sm: StateMachine[T.Any, T.Any, T.Any],  #360 (line in Coconut source)
    hist: History[T.Any, T.Any]  #361 (line in Coconut source)
    ) -> T.Any:  #362 (line in Coconut source)
    """
    mkModel :: StateMachine model cmd m resp -> History cmd resp -> model Concrete
    -- the model after a history, in one of the orders that its commands could have been done in
    """  #366 (line in Coconut source)
    return reduce(  #367 (line in Coconut source)
        lambda model, op: sm.transition(model, op.command, op.response),  #368 (line in Coconut source)
        (operationsPath)((interleavings)(hist.unHistory)),  #369 (line in Coconut source)
        sm.initModel)  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkModel)  #359 (line in Coconut source)


__all__ = [  #374 (line in Coconut source)
    "Opaque",  #375 (line in Coconut source)
    "Reference",  #376 (line in Coconut source)
    "Symbolic",  #377 (line in Coconut source)
    "Concrete",  #378 (line in Coconut source)
    "Var",  #379 (line in Coconut source)
    "concrete",  #380 (line in Coconut source)
    "opaque",  #381 (line in Coconut source)
    "reference",  #382 (line in Coconut source)
    "Counter",  #383 (line in Coconut source)
    "newCounter",  #384 (line in Coconut source)
    "GenSym",  #385 (line in Coconut source)
    "genSym",  #386 (line in Coconut source)
    "runGenSym",  #387 (line in Coconut source)
    "noCleanup",  #388 (line in Coconut source)
    "StateMachine",  #389 (line in Coconut source)
    "Command",  #390 (line in Coconut source)
    "getCommand",  #391 (line in Coconut source)
    "Commands",  #392 (line in Coconut source)
    "lengthCommands",  #393 (line in Coconut source)
    "ParallelCommands",  #394 (line in Coconut source)
    "getUsedVars",  #395 (line in Coconut source)
    "Reason",  #396 (line in Coconut source)
    "Ok",  #397 (line in Coconut source)
    "PreconditionFailed",  #398 (line in Coconut source)
    "PostconditionFailed",  #399 (line in Coconut source)
    "InvariantBroken",  #400 (line in Coconut source)
    "ExceptionThrown",  #401 (line in Coconut source)
    "MockSemanticsMismatch",  #402 (line in Coconut source)
    "isOK",  #403 (line in Coconut source)
    "Environment",  #404 (line in Coconut source)
    "EnvironmentValueNotFound",  #405 (line in Coconut source)
    "reify",  #406 (line in Coconut source)
    "Pid",  #407 (line in Coconut source)
    "HistoryEvent",  #408 (line in Coconut source)
    "Invocation",  #409 (line in Coconut source)
    "Response",  #410 (line in Coconut source)
    "Exception",  #411 (line in Coconut source)
    "History",  #412 (line in Coconut source)
    "Operation",  #413 (line in Coconut source)
    "Done",  #414 (line in Coconut source)
    "Crash",  #415 (line in Coconut source)
    "makeOperations",  #416 (line in Coconut source)
    "interleavings",  #417 (line in Coconut source)
    "operationsPath",  #418 (line in Coconut source)
    "completeHistory",  #419 (line in Coconut source)
    "mkModel"]  #420 (line in Coconut source)
