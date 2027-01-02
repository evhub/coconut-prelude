#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf6b4b7e3

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Test/DejaFu/Conc/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.DejaFu.Conc: running a concurrent program once, with a scheduler of your
choice.

A program is an IO action, or one with a setup, whose threads aren't
interrupted, and maybe a teardown too.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.masking import MaskingState  #12 (line in Coconut source)
from prelude.base.masking import Unmasked  #12 (line in Coconut source)
from prelude.base.masking import MaskedInterruptible  #12 (line in Coconut source)
from prelude.base.masking import MaskedUninterruptible  #12 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import either  #15 (line in Coconut source)
from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.Control.Exception import displayException  #17 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryReadMVar  #18 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #19 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #19 (line in Coconut source)
from prelude.Data.IORef import IORef  #20 (line in Coconut source)
from prelude.Data.IORef import readIORef  #20 (line in Coconut source)
from prelude.Test.DejaFu.Conc.Internal import Execution  #21 (line in Coconut source)
from prelude.Test.DejaFu.Conc.Internal import _Context  #21 (line in Coconut source)
from prelude.Test.DejaFu.Conc.Internal import _Names  #21 (line in Coconut source)
from prelude.Test.DejaFu.Conc.Internal import _alone  #21 (line in Coconut source)
from prelude.Test.DejaFu.Conc.Internal import _go  #21 (line in Coconut source)
from prelude.Test.DejaFu.Conc.Internal import _register  #21 (line in Coconut source)
from prelude.Test.DejaFu.Conc.Internal import _starting  #21 (line in Coconut source)
from prelude.Test.DejaFu.Schedule import Scheduler  #30 (line in Coconut source)
from prelude.Test.DejaFu.Schedule import makeNonPreemptive  #30 (line in Coconut source)
from prelude.Test.DejaFu.Schedule import randomSched  #30 (line in Coconut source)
from prelude.Test.DejaFu.Schedule import randomSchedNP  #30 (line in Coconut source)
from prelude.Test.DejaFu.Schedule import roundRobinSched  #30 (line in Coconut source)
from prelude.Test.DejaFu.Schedule import roundRobinSchedNP  #30 (line in Coconut source)
from prelude.Test.DejaFu.Internal import didYield  #38 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.DejaFu.Types")  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Test.DejaFu.Types import *  # NOQA (re-exported)  #39 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #39 (line in Coconut source)


# Programs:


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_fields_WithSetup(_coconut.typing.Tuple['IO[_coconut_typevar_X_0]', '_coconut.typing.Callable[[_coconut_typevar_X_0], IO[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_A_0]):  #45 (line in Coconut source)
        __match_args__ = ('setup', 'program')  #45 (line in Coconut source)
        def __new__(cls, setup: 'IO[_coconut_typevar_X_0]', program: '_coconut.typing.Callable[[_coconut_typevar_X_0], IO[_coconut_typevar_A_0]]'):  #45 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def setup(self) -> 'IO[_coconut_typevar_X_0]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def program(self) -> '_coconut.typing.Callable[[_coconut_typevar_X_0], IO[_coconut_typevar_A_0]]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields_WithSetup(_coconut.NamedTuple("WithSetup", [("setup", 'IO[_coconut_typevar_X_0]'), ("program", '_coconut.typing.Callable[[_coconut_typevar_X_0], IO[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_A_0]):  #45 (line in Coconut source)
        __slots__ = ()  #45 (line in Coconut source)
class WithSetup(_coconut_data_fields_WithSetup[_coconut_typevar_X_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_A_0]):  #45 (line in Coconut source)
    """
    A program that starts by setting something up, which isn't what's being
    tested, so no threads are interrupted there.
    """  #49 (line in Coconut source)


    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('setup', 'program')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        setup: IO[_coconut_typevar_X_0]  #45 (line in Coconut source)
        program: _coconut.typing.Callable[[_coconut_typevar_X_0], IO[_coconut_typevar_A_0]]  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (setup, program,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('setup', 'program'))  #45 (line in Coconut source)

_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #52 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #52 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #52 (line in Coconut source)
if TYPE_CHECKING:  #52 (line in Coconut source)
    class _coconut_data_fields_WithSetupAndTeardown(_coconut.typing.Tuple['IO[_coconut_typevar_X_1]', '_coconut.typing.Callable[[_coconut_typevar_X_1], IO[_coconut_typevar_A_1]]', '_coconut.typing.Callable[[_coconut_typevar_X_1, Either[Condition, _coconut_typevar_A_1]], IO[_coconut_typevar_B_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_A_1, _coconut_typevar_B_0]):  #52 (line in Coconut source)
        __match_args__ = ('setup', 'program', 'teardown')  #52 (line in Coconut source)
        def __new__(cls,  #52 (line in Coconut source)
            setup: 'IO[_coconut_typevar_X_1]',  #53 (line in Coconut source)
            program: '_coconut.typing.Callable[[_coconut_typevar_X_1], IO[_coconut_typevar_A_1]]',  #54 (line in Coconut source)
            teardown: '_coconut.typing.Callable[[_coconut_typevar_X_1, Either[Condition, _coconut_typevar_A_1]], IO[_coconut_typevar_B_0]]'):  #55 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #52 (line in Coconut source)
        @_coconut.property  #52 (line in Coconut source)
        def setup(self) -> 'IO[_coconut_typevar_X_1]':  #52 (line in Coconut source)
            raise _coconut.NotImplementedError()  #52 (line in Coconut source)
        @_coconut.property  #52 (line in Coconut source)
        def program(self) -> '_coconut.typing.Callable[[_coconut_typevar_X_1], IO[_coconut_typevar_A_1]]':  #52 (line in Coconut source)
            raise _coconut.NotImplementedError()  #52 (line in Coconut source)
        @_coconut.property  #52 (line in Coconut source)
        def teardown(self) -> '_coconut.typing.Callable[[_coconut_typevar_X_1, Either[Condition, _coconut_typevar_A_1]], IO[_coconut_typevar_B_0]]':  #52 (line in Coconut source)
            raise _coconut.NotImplementedError()  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    class _coconut_data_fields_WithSetupAndTeardown(_coconut.NamedTuple("WithSetupAndTeardown", [("setup", 'IO[_coconut_typevar_X_1]'), ("program", '_coconut.typing.Callable[[_coconut_typevar_X_1], IO[_coconut_typevar_A_1]]'), ("teardown", '_coconut.typing.Callable[[_coconut_typevar_X_1, Either[Condition, _coconut_typevar_A_1]], IO[_coconut_typevar_B_0]]')]), _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_A_1, _coconut_typevar_B_0]):  #52 (line in Coconut source)
        __slots__ = ()  #52 (line in Coconut source)
class WithSetupAndTeardown(_coconut_data_fields_WithSetupAndTeardown[_coconut_typevar_X_1, _coconut_typevar_A_1, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_A_1, _coconut_typevar_B_0]):  #52 (line in Coconut source)
    """
    A program that also ends with something to look at how it went, even if it
    failed, whose result is the program's.
    """  #60 (line in Coconut source)


    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('setup', 'program', 'teardown')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        setup: IO[_coconut_typevar_X_1]  #52 (line in Coconut source)
        program: _coconut.typing.Callable[[_coconut_typevar_X_1], IO[_coconut_typevar_A_1]]  #52 (line in Coconut source)
        teardown: _coconut.typing.Callable[[_coconut_typevar_X_1, Either[Condition, _coconut_typevar_A_1]], IO[_coconut_typevar_B_0]]  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (setup, program, teardown,) = _coconut.data_field_getters(3)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('setup', 'program', 'teardown'))  #52 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #63 (line in Coconut source)
if TYPE_CHECKING:  #63 (line in Coconut source)
    Program = _coconut.TypeAliasType("Program", '_coconut.typing.Union[IO[_coconut_typevar_A_2], WithSetup[T.Any, _coconut_typevar_A_2], WithSetupAndTeardown[T.Any, T.Any, _coconut_typevar_A_2]]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    Program = _coconut_type_alias('Program', '_coconut.typing.Union[IO[_coconut_typevar_A_2], WithSetup[T.Any, _coconut_typevar_A_2], WithSetupAndTeardown[T.Any, T.Any, _coconut_typevar_A_2]]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #63 (line in Coconut source)



_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #66 (line in Coconut source)

def withSetup(setup: IO[_coconut_typevar_X_2], program: _coconut.typing.Callable[[_coconut_typevar_X_2], IO[_coconut_typevar_A_3]]) -> WithSetup[_coconut_typevar_X_2, _coconut_typevar_A_3]:  #66 (line in Coconut source)
    """
    withSetup :: Program Basic n x -> (x -> Program Basic n a) -> Program (WithSetup x) n a
    """  #69 (line in Coconut source)
    return WithSetup(setup, program)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSetup)  #66 (line in Coconut source)


_coconut_typevar_X_3 = _coconut.typing.TypeVar("_coconut_typevar_X_3", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #73 (line in Coconut source)

def withTeardown(  #73 (line in Coconut source)
    teardown: _coconut.typing.Callable[[_coconut_typevar_X_3, Either[Condition, _coconut_typevar_A_4]], IO[_coconut_typevar_B_1]],  #74 (line in Coconut source)
    program: WithSetup[_coconut_typevar_X_3, _coconut_typevar_A_4]  #75 (line in Coconut source)
    ) -> WithSetupAndTeardown[_coconut_typevar_X_3, _coconut_typevar_A_4, _coconut_typevar_B_1]:  #76 (line in Coconut source)
    """
    withTeardown :: (x -> Either Condition y -> Program Basic n a) -> Program (WithSetup x) n y
        -> Program (WithSetupAndTeardown x y) n a
    """  #80 (line in Coconut source)
    return WithSetupAndTeardown(program.setup, program.program, teardown)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTeardown)  #73 (line in Coconut source)


_coconut_typevar_X_4 = _coconut.typing.TypeVar("_coconut_typevar_X_4", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #84 (line in Coconut source)

def withSetupAndTeardown(  #84 (line in Coconut source)
    setup: IO[_coconut_typevar_X_4],  #85 (line in Coconut source)
    teardown: _coconut.typing.Callable[[_coconut_typevar_X_4, Either[Condition, _coconut_typevar_A_5]], IO[_coconut_typevar_B_2]],  #86 (line in Coconut source)
    program: _coconut.typing.Callable[[_coconut_typevar_X_4], IO[_coconut_typevar_A_5]]  #87 (line in Coconut source)
    ) -> WithSetupAndTeardown[_coconut_typevar_X_4, _coconut_typevar_A_5, _coconut_typevar_B_2]:  #88 (line in Coconut source)
    """
    withSetupAndTeardown :: Program Basic n x -> (x -> Either Condition y -> Program Basic n a)
        -> (x -> Program Basic n y) -> Program (WithSetupAndTeardown x y) n a
    """  #92 (line in Coconut source)
    return WithSetupAndTeardown(setup, program, teardown)  #93 (line in Coconut source)


# Invariants:


#: an action that raises an exception if something isn't as it should be, and that only looks
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSetupAndTeardown)  #84 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #100 (line in Coconut source)
if TYPE_CHECKING:  #100 (line in Coconut source)
    Invariant = _coconut.TypeAliasType("Invariant", 'IO[_coconut_typevar_A_6]', type_params=(_coconut_typevar_A_6,))  # type: _coconut.typing.TypeAlias  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    Invariant = _coconut_type_alias('Invariant', 'IO[_coconut_typevar_A_6]', _coconut.globals(), None, None, (_coconut_typevar_A_6,))  #100 (line in Coconut source)



@_coconut_tco  #103 (line in Coconut source)
def registerInvariant(invariant: Invariant[T.Any]) -> IO[Unit]:  #103 (line in Coconut source)
    """
    registerInvariant :: Invariant n a -> Program Basic n ()
    -- checks invariant after every step from here on (or from the end of the
    --  setup, if it's in one), and fails if it ever raises an exception. In a
    --  program that isn't being tested, this does nothing
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_register, invariant))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(registerInvariant)  #103 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def inspectIORef(ref: IORef[_coconut_typevar_A_7]) -> Invariant[_coconut_typevar_A_7]:  #113 (line in Coconut source)
    """
    inspectIORef :: ModelIORef n a -> Invariant n a
    -- what's in it, ignoring any writes that only some of the threads can see
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(readIORef)(ref)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inspectIORef)  #113 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def inspectMVar(mvar: MVar[_coconut_typevar_A_8]) -> Invariant[Maybe[_coconut_typevar_A_8]]:  #121 (line in Coconut source)
    """
    inspectMVar :: ModelMVar n a -> Invariant n (Maybe a)
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(tryReadMVar)(mvar)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inspectMVar)  #121 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def inspectTVar(tvar: TVar[_coconut_typevar_A_9]) -> Invariant[_coconut_typevar_A_9]:  #128 (line in Coconut source)
    """
    inspectTVar :: ModelTVar n a -> Invariant n a
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(readTVarIO)(tvar)  #132 (line in Coconut source)


# Running programs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inspectTVar)  #128 (line in Coconut source)


if TYPE_CHECKING:  #138 (line in Coconut source)
    _Start = _coconut.TypeAliasType("_Start", '(_coconut.typing.Tuple[_Context, _coconut.typing.Callable[[Execution[T.Any, T.Any]], Execution[T.Any, T.Any]]])')  # type: _coconut.typing.TypeAlias  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    _Start = _coconut_type_alias('_Start', '(_coconut.typing.Tuple[_Context, _coconut.typing.Callable[[Execution[T.Any, T.Any]], Execution[T.Any, T.Any]]])', _coconut.globals())  #138 (line in Coconut source)



if TYPE_CHECKING:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def _prepare(program: Program[T.Any], memtype: MemType) -> Either[Execution[T.Any, T.Any], _Start]:  #141 (line in Coconut source)
        """
    The context in which a program starts, after its setup, and what to do with
    its execution, unless the setup failed.
    """  #141 (line in Coconut source)

        if _coconut.isinstance(program, WithSetup):  #150 (line in Coconut source)
            _coconut_case_setup_0 = program.setup  #150 (line in Coconut source)
            _coconut_case_program_0 = program.program  #150 (line in Coconut source)
            return _set_up(  #150 (line in Coconut source)
                _alone(_Context(_Names(), memtype), _coconut_case_setup_0), memtype, _coconut_case_program_0, lambda _: ident)  #151 (line in Coconut source)
        if _coconut.isinstance(program, WithSetupAndTeardown):  #153 (line in Coconut source)
            _coconut_case_setup_1 = program.setup  #153 (line in Coconut source)
            _coconut_case_program_1 = program.program  #153 (line in Coconut source)
            teardown = program.teardown  #153 (line in Coconut source)
            return _set_up(  #153 (line in Coconut source)
                _alone(_Context(_Names(), memtype), _coconut_case_setup_1), memtype,  #154 (line in Coconut source)
                _coconut_case_program_1, lambda x: _coconut_partial(_torn_down, _coconut_partial(teardown, x)))  #157 (line in Coconut source)
        io = program  #159 (line in Coconut source)
        return Right((_starting(_Context(_Names(), memtype), io), ident))  #159 (line in Coconut source)


else:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    @_coconut_match_params('1 program, memtype', {"program": 'Program[T.Any]', "memtype": 'MemType', "return": 'Either[Execution[T.Any, T.Any], _Start]'})  #141 (line in Coconut source)
    def _prepare(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)
        """
    The context in which a program starts, after its setup, and what to do with
    its execution, unless the setup failed.
    """  #141 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #141 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #141 (line in Coconut source)
        if not _coconut_match_check_0:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("memtype" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #150 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("memtype")  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, WithSetup if TYPE_CHECKING or _coconut_type(WithSetup) is _coconut_type else _coconut_checkable(WithSetup)):  #150 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is WithSetup and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, WithSetup, 'WithSetup', 2)  #150 (line in Coconut source)
                    _coconut_match_set_name_memtype = _coconut_match_temp_1  #150 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #150 (line in Coconut source)
                        _coconut_match_set_name_setup = _coconut_match_temp_2[0]  #150 (line in Coconut source)
                        _coconut_match_set_name_program = _coconut_match_temp_2[1]  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                setup = _coconut_match_set_name_setup  #150 (line in Coconut source)
                program = _coconut_match_set_name_program  #150 (line in Coconut source)
                memtype = _coconut_match_set_name_memtype  #150 (line in Coconut source)

                return _coconut_tail_call_of(_set_up)(  #150 (line in Coconut source)
                    _alone(_Context(_Names(), memtype), setup), memtype, program, lambda _: ident)  #151 (line in Coconut source)

        if not _coconut_match_check_0:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #153 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("memtype" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #153 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("memtype")  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, WithSetupAndTeardown if TYPE_CHECKING or _coconut_type(WithSetupAndTeardown) is _coconut_type else _coconut_checkable(WithSetupAndTeardown)):  #153 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is WithSetupAndTeardown and _coconut.len(_coconut_match_temp_3) == 3 else _coconut_match_data_fields(_coconut_match_temp_3, WithSetupAndTeardown, 'WithSetupAndTeardown', 3)  #153 (line in Coconut source)
                    _coconut_match_set_name_memtype = _coconut_match_temp_4  #153 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #153 (line in Coconut source)
                        _coconut_match_set_name_setup = _coconut_match_temp_5[0]  #153 (line in Coconut source)
                        _coconut_match_set_name_program = _coconut_match_temp_5[1]  #153 (line in Coconut source)
                        _coconut_match_set_name_teardown = _coconut_match_temp_5[2]  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_0 = True  #153 (line in Coconut source)
            if _coconut_match_check_0:  #153 (line in Coconut source)
                setup = _coconut_match_set_name_setup  #153 (line in Coconut source)
                program = _coconut_match_set_name_program  #153 (line in Coconut source)
                teardown = _coconut_match_set_name_teardown  #153 (line in Coconut source)
                memtype = _coconut_match_set_name_memtype  #153 (line in Coconut source)

                return _coconut_tail_call_of(_set_up)(  #153 (line in Coconut source)
                    _alone(_Context(_Names(), memtype), setup),  #154 (line in Coconut source)
                    memtype,  #155 (line in Coconut source)
                    program,  #156 (line in Coconut source)
                    lambda x: _coconut_partial(_torn_down, _coconut_partial(teardown, x)))  #157 (line in Coconut source)

        if not _coconut_match_check_0:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("io" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("memtype" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("io")  #159 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("memtype")  #159 (line in Coconut source)
                _coconut_match_set_name_io = _coconut_match_temp_6  #159 (line in Coconut source)
                _coconut_match_set_name_memtype = _coconut_match_temp_7  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_0 = True  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)
                io = _coconut_match_set_name_io  #159 (line in Coconut source)
                memtype = _coconut_match_set_name_memtype  #159 (line in Coconut source)

                return _coconut_tail_call_of(Right)((_starting(_Context(_Names(), memtype), io), ident))  #159 (line in Coconut source)



        if _coconut_match_check_0 is False:  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prepare', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)




if TYPE_CHECKING:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def _set_up(setup: Execution[T.Any, T.Any], memtype: MemType, program: _coconut.typing.Callable[[T.Any], IO[T.Any]], finish: _coconut.typing.Callable[[T.Any], T.Any]) -> Either[Execution[T.Any, T.Any], _Start]:  #162 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Execution, 'Execution', 4)  # type: _coconut_matched_fields  #169 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
        if _coconut.isinstance(setup, Execution) and _coconut.bool():  #169 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Execution)(setup))[0]  #169 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Right)  #169 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_0))[0]  #169 (line in Coconut source)
            ctx = _coconut.data_fields_tuple(_coconut.fields_of(Execution)(setup))[3]  #169 (line in Coconut source)
            return Right((  #169 (line in Coconut source)
                _starting(ctx._replace(memtype=memtype), (bind)(IO.__pure__(x), program)),  #170 (line in Coconut source)
                finish(x)))  #171 (line in Coconut source)
        failed = _coconut_sentinel  #173 (line in Coconut source)
        return Left(failed)  #173 (line in Coconut source)


else:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    @_coconut_match_params('1 setup, memtype, program, finish', {"setup": 'Execution[T.Any, T.Any]', "memtype": 'MemType', "program": '_coconut.typing.Callable[[T.Any], IO[T.Any]]', "finish": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'Either[Execution[T.Any, T.Any], _Start]'})  #162 (line in Coconut source)
    def _set_up(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #162 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #162 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #162 (line in Coconut source)
        if not _coconut_match_check_1:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("memtype" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("program" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("finish" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #169 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("memtype")  #169 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("program")  #169 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("finish")  #169 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Execution if TYPE_CHECKING or _coconut_type(Execution) is _coconut_type else _coconut_checkable(Execution)):  #169 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_8, Execution, 'Execution', 4)  # type: _coconut_matched_fields  #169 (line in Coconut source)
                    _coconut_match_set_name_memtype = _coconut_match_temp_9  #169 (line in Coconut source)
                    _coconut_match_set_name_program = _coconut_match_temp_10  #169 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_11  #169 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #169 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12[0]  #169 (line in Coconut source)
                        _coconut_match_set_name_ctx = _coconut_match_temp_12[3]  #169 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_13, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #169 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Right, 'Right', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
                            if _coconut_match_temp_14 is not None:  #169 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_14[0]  #169 (line in Coconut source)
                                if not _coconut_match_kwargs:  #169 (line in Coconut source)
                                    _coconut_match_check_1 = True  #169 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #169 (line in Coconut source)
                                _coconut_match_check_1 = None  #169 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_13, Right, 'Right', 1, ())  #169 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #169 (line in Coconut source)
                        _coconut_match_check_1 = None  #169 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Execution, 'Execution', 4, ())  #169 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                x = _coconut_match_set_name_x  #169 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #169 (line in Coconut source)
                memtype = _coconut_match_set_name_memtype  #169 (line in Coconut source)
                program = _coconut_match_set_name_program  #169 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #169 (line in Coconut source)

                return _coconut_tail_call_of(Right)((  #169 (line in Coconut source)
                    _starting(ctx._replace(memtype=memtype), (bind)(IO.__pure__(x), program)),  #170 (line in Coconut source)
                    finish(x)))  #171 (line in Coconut source)

        if not _coconut_match_check_1:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("failed" not in _coconut_match_kwargs):  #173 (line in Coconut source)
                _coconut_match_set_name_failed = _coconut_match_args[0]  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_1 = True  #173 (line in Coconut source)
            if _coconut_match_check_1:  #173 (line in Coconut source)
                failed = _coconut_match_set_name_failed  #173 (line in Coconut source)

                return _coconut_tail_call_of(Left)(failed)  #173 (line in Coconut source)



        if not _coconut_match_check_1:  #162 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _set_up', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #162 (line in Coconut source)




@_coconut_tco  #176 (line in Coconut source)
def _torn_down(  #176 (line in Coconut source)
    teardown: _coconut.typing.Callable[[T.Any], IO[T.Any]],  #177 (line in Coconut source)
    execution: Execution[T.Any, T.Any]  #178 (line in Coconut source)
    ) -> Execution[T.Any, T.Any]:  #179 (line in Coconut source)
    ctx = execution.context.flushed()._replace(threads={}, invariants=())  #180 (line in Coconut source)
    return _coconut_tail_call_of(execution._replace)(result=_alone(ctx, teardown(execution.result)).result)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_torn_down)  #176 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def _execute(  #184 (line in Coconut source)
    sched: Scheduler[T.Any],  #185 (line in Coconut source)
    memtype: MemType,  #186 (line in Coconut source)
    state: T.Any,  #187 (line in Coconut source)
    program: Program[T.Any]  #188 (line in Coconut source)
    ) -> Execution[T.Any, T.Any]:  #189 (line in Coconut source)
    if TYPE_CHECKING:  #190 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(finish(_go(sched, True, ctx, state, None, ()))) for [ctx, finish] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #192 (line in Coconut source)
    else:  #190 (line in Coconut source)
        @_coconut_tco  #190 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #190 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut.unmatched  #190 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut.unmatched  #190 (line in Coconut source)
                ctx = _coconut.unmatched  #192 (line in Coconut source)
                finish = _coconut.unmatched  #192 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #192 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #190 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #190 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ctx, finish))', _coconut_match_args, _coconut_match_kwargs)  #190 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_args[0]  #190 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2)):  #190 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ctx, finish))', _coconut_match_args, _coconut_match_kwargs)  #190 (line in Coconut source)
            _coconut_match_set_name_ctx = _coconut_match_temp_15[0]  #190 (line in Coconut source)
            _coconut_match_set_name_finish = _coconut_match_temp_15[1]  #190 (line in Coconut source)
            if _coconut_match_kwargs:  #190 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ctx, finish))', _coconut_match_args, _coconut_match_kwargs)  #190 (line in Coconut source)
            ctx = _coconut_match_set_name_ctx  #190 (line in Coconut source)
            finish = _coconut_match_set_name_finish  #190 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #190 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ctx, finish))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #190 (line in Coconut source)
            return _coconut_tail_call_of(finish)(_go(sched, True, ctx, state, None, ()))  #192 (line in Coconut source)

    return _coconut_tail_call_of(either)(  #190 (line in Coconut source)
        lambda failed: failed._replace(state=state),  #191 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(finish(_go(sched, True, ctx, state, None, ()))) for [ctx, finish] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #192 (line in Coconut source)
        _prepare(program, memtype))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_execute)  #184 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #197 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #197 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def runConcurrent(  #197 (line in Coconut source)
    sched: Scheduler[_coconut_typevar_S_0],  #198 (line in Coconut source)
    memtype: MemType,  #199 (line in Coconut source)
    state: _coconut_typevar_S_0,  #200 (line in Coconut source)
    program: Program[_coconut_typevar_A_10]  #201 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Either[Condition, _coconut_typevar_A_10], _coconut_typevar_S_0, Trace])]:  #202 (line in Coconut source)
    """
    runConcurrent :: MonadDejaFu n => Scheduler s -> MemType -> s -> Program pty n a
        -> n (Either Condition a, s, Trace)
    -- runs program once, with a scheduler and its state
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _execute(sched, memtype, state, program)[:3])  #208 (line in Coconut source)


# Showing executions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runConcurrent)  #197 (line in Coconut source)


def showCondition(condition: Condition) -> str:  #214 (line in Coconut source)
    """
    showCondition :: Condition -> String
    """  #217 (line in Coconut source)
    _coconut_case_match_to_0 = condition  #218 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #219 (line in Coconut source)
    if TYPE_CHECKING:  #219 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #219 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Abort if TYPE_CHECKING or _coconut_type(Abort) is _coconut_type else _coconut_checkable(Abort)):  #219 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_0, Abort, 'Abort', 0)  # type: _coconut_matched_fields  #219 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #219 (line in Coconut source)
            _coconut_case_match_check_0 = True  #219 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #219 (line in Coconut source)
        return "[abort]"  #219 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #220 (line in Coconut source)
        if TYPE_CHECKING:  #220 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #220 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Deadlock if TYPE_CHECKING or _coconut_type(Deadlock) is _coconut_type else _coconut_checkable(Deadlock)):  #220 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_0, Deadlock, 'Deadlock', 0)  # type: _coconut_matched_fields  #220 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #220 (line in Coconut source)
                _coconut_case_match_check_0 = True  #220 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #220 (line in Coconut source)
            return "[deadlock]"  #220 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #221 (line in Coconut source)
        if TYPE_CHECKING:  #221 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #221 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut.unmatched  #221 (line in Coconut source)
            exc = _coconut.unmatched  #221 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, UncaughtException if TYPE_CHECKING or _coconut_type(UncaughtException) is _coconut_type else _coconut_checkable(UncaughtException)):  #221 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_0, UncaughtException, 'UncaughtException', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #221 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_18[0]  #221 (line in Coconut source)
                _coconut_case_match_check_0 = True  #221 (line in Coconut source)
        if _coconut_case_match_check_0:  #221 (line in Coconut source)
            exc = _coconut_match_set_name_exc  #221 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #221 (line in Coconut source)
            return f"[{displayException(exc)}]"  #221 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #222 (line in Coconut source)
        if TYPE_CHECKING:  #222 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #222 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, InvariantFailure if TYPE_CHECKING or _coconut_type(InvariantFailure) is _coconut_type else _coconut_checkable(InvariantFailure)):  #222 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_0, InvariantFailure, 'InvariantFailure', 1)  # type: _coconut_matched_fields  #222 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #222 (line in Coconut source)
                _coconut_case_match_check_0 = True  #222 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #222 (line in Coconut source)
            return "[invariant failure]"  #222 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #218 (line in Coconut source)
        if TYPE_CHECKING:  #218 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #218 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Abort, 0)[0] or Abort) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Deadlock, 0)[0] or Deadlock) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(UncaughtException, 1)[0] or UncaughtException) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(InvariantFailure, 1)[0] or InvariantFailure):  #218 (line in Coconut source)
                _coconut.match_already_handled()  #218 (line in Coconut source)
            else:  #218 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #218 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #218 (line in Coconut source)

    raise _coconut_MatchError('match condition:', _coconut_case_match_to_0)  #218 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCondition)  #214 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    def _shown_step(yielded: bool, decision: Decision, action: ThreadAction) -> str:  #225 (line in Coconut source)
        """A step, after one that yielded or didn't."""  #225 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #225 (line in Coconut source)
            if _coconut.isinstance(action, _coconut.unhandled_data_type(CommitIORef, 2)[0] or CommitIORef):  #225 (line in Coconut source)
                pass  #225 (line in Coconut source)
            else:  #225 (line in Coconut source)
                _coconut.match_unhandled(action)  #225 (line in Coconut source)
                if _coconut.isinstance(decision, _coconut.unhandled_data_type(Start, 1)[0] or Start) or _coconut.isinstance(decision, _coconut.unhandled_data_type(SwitchTo, 1)[0] or SwitchTo) or _coconut.isinstance(decision, _coconut.unhandled_data_type(Continue, 0)[0] or Continue):  #225 (line in Coconut source)
                    pass  #225 (line in Coconut source)
                else:  #225 (line in Coconut source)
                    _coconut.match_must_be_total(decision)  #225 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, CommitIORef, 'CommitIORef', 2)  # type: _coconut_matched_fields  #228 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Start, 'Start', 1)  # type: _coconut_matched_fields  #229 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, SwitchTo, 'SwitchTo', 1)  # type: _coconut_matched_fields  #230 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Continue, 'Continue', 0)  # type: _coconut_matched_fields  #231 (line in Coconut source)
        if _coconut.isinstance(action, CommitIORef):  #228 (line in Coconut source)
            return "C-"  #228 (line in Coconut source)
        if _coconut.isinstance(decision, Start):  #229 (line in Coconut source)
            _coconut_case_t_0 = _coconut.data_fields_tuple(_coconut.fields_of(Start)(decision))[0]  #229 (line in Coconut source)
            return f"S{_coconut_case_t_0}-"  #229 (line in Coconut source)
        if _coconut.isinstance(decision, SwitchTo):  #230 (line in Coconut source)
            _coconut_case_t_1 = _coconut.data_fields_tuple(_coconut.fields_of(SwitchTo)(decision))[0]  #230 (line in Coconut source)
            return f"{'p' if yielded else 'P'}{_coconut_case_t_1}-"  #230 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Continue, _coconut.typing.cast(Continue, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #231 (line in Coconut source)
        if _coconut.is_instance(decision, _coconut_case_instance_0):  #231 (line in Coconut source)
            return "-"  #231 (line in Coconut source)


        raise _coconut.NotImplementedError  #225 (line in Coconut source)
else:  #225 (line in Coconut source)
    @_coconut_match_params('3 yielded, decision, action', {"yielded": 'bool', "decision": 'Decision', "action": 'ThreadAction', "return": 'str'})  #225 (line in Coconut source)
    def _shown_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)
        """A step, after one that yielded or didn't."""  #225 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        if not _coconut_match_check_2:  #228 (line in Coconut source)
            if _coconut_match_args_len == 3:  #228 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2]  #228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, CommitIORef if TYPE_CHECKING or _coconut_type(CommitIORef) is _coconut_type else _coconut_checkable(CommitIORef)):  #228 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, CommitIORef, 'CommitIORef', 2)  # type: _coconut_matched_fields  #228 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_2 = True  #228 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #228 (line in Coconut source)
                        _coconut_match_check_2 = None  #228 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_20, CommitIORef, 'CommitIORef', 2, ())  #228 (line in Coconut source)
            if _coconut_match_check_2:  #228 (line in Coconut source)

                return "C-"  #228 (line in Coconut source)

        if not _coconut_match_check_2:  #229 (line in Coconut source)
            if _coconut_match_args_len == 3:  #229 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Start if TYPE_CHECKING or _coconut_type(Start) is _coconut_type else _coconut_checkable(Start)):  #229 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Start, 'Start', 1)  # type: _coconut_matched_fields  #229 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #229 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_23[0]  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_2 = True  #229 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #229 (line in Coconut source)
                        _coconut_match_check_2 = None  #229 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, Start, 'Start', 1, ())  #229 (line in Coconut source)
            if _coconut_match_check_2:  #229 (line in Coconut source)
                t = _coconut_match_set_name_t  #229 (line in Coconut source)

                return f"S{t}-"  #229 (line in Coconut source)

        if not _coconut_match_check_2:  #230 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("yielded" not in _coconut_match_kwargs):  #230 (line in Coconut source)
                _coconut_match_set_name_yielded = _coconut_match_args[0]  #230 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #230 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, SwitchTo if TYPE_CHECKING or _coconut_type(SwitchTo) is _coconut_type else _coconut_checkable(SwitchTo)):  #230 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, SwitchTo, 'SwitchTo', 1)  # type: _coconut_matched_fields  #230 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #230 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_25[0]  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_2 = True  #230 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #230 (line in Coconut source)
                        _coconut_match_check_2 = None  #230 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, SwitchTo, 'SwitchTo', 1, ())  #230 (line in Coconut source)
            if _coconut_match_check_2:  #230 (line in Coconut source)
                yielded = _coconut_match_set_name_yielded  #230 (line in Coconut source)
                t = _coconut_match_set_name_t  #230 (line in Coconut source)

                return f"{'p' if yielded else 'P'}{t}-"  #230 (line in Coconut source)

        if not _coconut_match_check_2:  #231 (line in Coconut source)
            if _coconut_match_args_len == 3:  #231 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #231 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Continue if TYPE_CHECKING or _coconut_type(Continue) is _coconut_type else _coconut_checkable(Continue)):  #231 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Continue, 'Continue', 0)  # type: _coconut_matched_fields  #231 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #231 (line in Coconut source)
                        if not _coconut_match_kwargs:  #231 (line in Coconut source)
                            _coconut_match_check_2 = True  #231 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #231 (line in Coconut source)
                        _coconut_match_check_2 = None  #231 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_26, Continue, 'Continue', 0, ())  #231 (line in Coconut source)
            if _coconut_match_check_2:  #231 (line in Coconut source)

                return "-"  #231 (line in Coconut source)



        if not _coconut_match_check_2:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_step', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #225 (line in Coconut source)




def showTrace(trace: Trace) -> str:  #234 (line in Coconut source)
    """
    showTrace :: Trace -> String
    -- S0 is where thread 0 started, P1 where thread 1 interrupted another (or p1
    --  if that had yielded), C where a write was committed, and - is any step
    """  #239 (line in Coconut source)
    return "".join(  #240 (line in Coconut source)
        [_shown_step(yielded, decision, action)  #241 (line in Coconut source)
        for yielded, (decision, _, action) in zip(  #242 (line in Coconut source)
            [False, *(didYield(action) for _, _, action in trace)], trace)]  #243 (line in Coconut source)
        ) or "<trace discarded>"  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showTrace)  #234 (line in Coconut source)


__all__ = [  #248 (line in Coconut source)
    "Program",  #249 (line in Coconut source)
    "WithSetup",  #250 (line in Coconut source)
    "WithSetupAndTeardown",  #251 (line in Coconut source)
    "withSetup",  #252 (line in Coconut source)
    "withTeardown",  #253 (line in Coconut source)
    "withSetupAndTeardown",  #254 (line in Coconut source)
    "Invariant",  #255 (line in Coconut source)
    "registerInvariant",  #256 (line in Coconut source)
    "inspectIORef",  #257 (line in Coconut source)
    "inspectMVar",  #258 (line in Coconut source)
    "inspectTVar",  #259 (line in Coconut source)
    "runConcurrent",  #260 (line in Coconut source)
    "Scheduler",  #261 (line in Coconut source)
    "randomSched",  #262 (line in Coconut source)
    "roundRobinSched",  #263 (line in Coconut source)
    "randomSchedNP",  #264 (line in Coconut source)
    "roundRobinSchedNP",  #265 (line in Coconut source)
    "makeNonPreemptive",  #266 (line in Coconut source)
    "MemType",  #267 (line in Coconut source)
    "SequentialConsistency",  #268 (line in Coconut source)
    "TotalStoreOrder",  #269 (line in Coconut source)
    "PartialStoreOrder",  #270 (line in Coconut source)
    "Condition",  #271 (line in Coconut source)
    "Abort",  #272 (line in Coconut source)
    "Deadlock",  #273 (line in Coconut source)
    "UncaughtException",  #274 (line in Coconut source)
    "InvariantFailure",  #275 (line in Coconut source)
    "Trace",  #276 (line in Coconut source)
    "Decision",  #277 (line in Coconut source)
    "ThreadAction",  #278 (line in Coconut source)
    "Lookahead",  #279 (line in Coconut source)
    "MaskingState",  #280 (line in Coconut source)
    "Unmasked",  #281 (line in Coconut source)
    "MaskedInterruptible",  #282 (line in Coconut source)
    "MaskedUninterruptible",  #283 (line in Coconut source)
    "showTrace",  #284 (line in Coconut source)
    "showCondition"]  #285 (line in Coconut source)
