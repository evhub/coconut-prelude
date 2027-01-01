#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3b617078

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Test/Falsify/Internal/Property.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Falsify.Internal.Property: falsify's properties, which are generators that
can fail, and that keep a log.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
import sys as _sys  #7 (line in Coconut source)

from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import asActionOf  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.foldable import mapM_  #11 (line in Coconut source)
from prelude.base.foldable import toList  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.Falsify.ProperFraction import ProperFraction  #14 (line in Coconut source)
from prelude.GHC.Stack import SrcLoc  #15 (line in Coconut source)
from prelude.GHC.Stack import _calling_frame  #15 (line in Coconut source)
from prelude.GHC.Stack import _location  #15 (line in Coconut source)
from prelude.Test.Falsify.Context import Context  #16 (line in Coconut source)
from prelude.Test.Falsify.Context import Execution  #16 (line in Coconut source)
from prelude.Test.Falsify.Context import Initial  #16 (line in Coconut source)
from prelude.Test.Falsify.Context import Static  #16 (line in Coconut source)
from prelude.Test.Falsify.Context import Iteration  #16 (line in Coconut source)
from prelude.Test.Falsify.Internal.Compound import path  #17 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import Gen  #18 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import _Pure  #18 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import captureLocalTree  #18 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import delay  #18 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import runGen  #18 (line in Coconut source)
from prelude.Test.Falsify.Internal.Shrinking import IsValidShrink  #21 (line in Coconut source)
from prelude.Test.Falsify.Internal.Shrinking import ShrinkExplanation  #21 (line in Coconut source)
from prelude.Test.Falsify.Internal.Shrinking import shrinkFrom  #21 (line in Coconut source)
from prelude.Test.Falsify.Internal.Shrinking import shrinkHistory  #21 (line in Coconut source)
from prelude.Test.Falsify.Internal.Shrinking import shrinkOutcome  #21 (line in Coconut source)
from prelude.Test.Falsify.Internal.Simple import toShrinkTreeWithContext  #24 (line in Coconut source)
from prelude.Test.Falsify.Predicate import Predicate  #25 (line in Coconut source)
from prelude.Test.Falsify.Predicate import eval  #25 (line in Coconut source)


# Test runs:


class _coconut_union_LogEntry(_coconut.union_base):  #31 (line in Coconut source)
    """
    data LogEntry = Generated CallStack String | Info String
    """  #34 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Generated], _coconut.typing.Type[Info]], ...]]'  #31 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LogEntry]]'  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        _coconut_union_variants = ('Generated', 'Info')  #31 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_LogEntry = _coconut.class_named(_coconut_py_str('LogEntry'))(_coconut_union_LogEntry)  #31 (line in Coconut source)
class Generated(_coconut_union_LogEntry, _coconut.NamedTuple("Generated", [("loc", 'Maybe[SrcLoc]'), ("value", 'str')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('loc', 'value')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        loc: Maybe[SrcLoc]  #35 (line in Coconut source)
        value: str  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (loc, value,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('loc', 'value'))  #35 (line in Coconut source)
class Info(_coconut_union_LogEntry, _coconut.NamedTuple("Info", [("message", 'str')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('message',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        message: str  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #36 (line in Coconut source)


if TYPE_CHECKING:  #31 (line in Coconut source)
    LogEntry: _coconut.typing.TypeAlias = Generated | Info  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _coconut_union_LogEntry.__union_variants__ = (Generated, Info)  #31 (line in Coconut source)
    _coconut_union_LogEntry.__union__ = _coconut_union_LogEntry  #31 (line in Coconut source)
    LogEntry = _coconut_union_LogEntry  #31 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    Log = _coconut.TypeAliasType("Log", 'T.Tuple[LogEntry, ...]')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    Log = _coconut_type_alias('Log', 'T.Tuple[LogEntry, ...]', _coconut.globals())  #39 (line in Coconut source)



class TestRun(_coconut.NamedTuple("TestRun", [("runLog", 'Log'), ("runDeterministic", 'bool'), ("runLabels", 'T.Mapping[str, frozenset[str]]')])):  #42 (line in Coconut source)
    """
    data TestRun = TestRun {runLog :: Log, runDeterministic :: Bool, runLabels :: Map String (Set String)}
    -- what happened (oldest first), whether nothing was generated, and the
    --  values of each label
    """  #51 (line in Coconut source)


    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('runLog', 'runDeterministic', 'runLabels')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        runLog: Log  #42 (line in Coconut source)
        runDeterministic: bool  #42 (line in Coconut source)
        runLabels: T.Mapping[str, frozenset[str]]  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runLog, runDeterministic, runLabels,) = _coconut.data_field_getters(3)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    def __new__(cls,  #42 (line in Coconut source)
        runLog: Log=(),  #43 (line in Coconut source)
        runDeterministic: bool=True,  #44 (line in Coconut source)
        runLabels: T.Mapping[str, frozenset[str]]=frozendict()):  #45 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (runLog, runDeterministic, runLabels))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #42 (line in Coconut source)
        _field_defaults = {"runLog": __new__.__defaults__[0], "runDeterministic": __new__.__defaults__[1], "runLabels": __new__.__defaults__[2]}  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runLog', 'runDeterministic', 'runLabels'))  #42 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #54 (line in Coconut source)
class _coconut_union_TestResult(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
    """
    data TestResult e a = TestPassed a | TestFailed e | TestDiscarded
    """  #57 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    if TYPE_CHECKING:  #54 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_TestResult[_coconut.typing.Any]], ...]]'  #54 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TestResult[_coconut.typing.Any]]]'  #54 (line in Coconut source)
    else:  #54 (line in Coconut source)
        _coconut_union_variants = ('TestPassed', 'TestFailed', 'TestDiscarded')  #54 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TestResult = _coconut.class_named(_coconut_py_str('TestResult'))(_coconut_union_TestResult)  #54 (line in Coconut source)
if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_data_fields_TestPassed(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
        __match_args__ = ('value',)  #58 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0'):  #58 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    class _coconut_data_fields_TestPassed(_coconut.NamedTuple("TestPassed", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
        __slots__ = ()  #58 (line in Coconut source)
class TestPassed(_coconut_union_TestResult[_coconut_typevar_A_0], _coconut_data_fields_TestPassed[_coconut_typevar_A_0], _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('value',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        value: _coconut_typevar_A_0  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #58 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_fields_TestFailed(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __match_args__ = ('error',)  #59 (line in Coconut source)
        def __new__(cls, error: 'T.Any') -> 'TestFailed[_coconut.typing.Any]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def error(self) -> 'T.Any':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields_TestFailed(_coconut.NamedTuple("TestFailed", [("error", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __slots__ = ()  #59 (line in Coconut source)
class TestFailed(_coconut_union_TestResult[_coconut_typevar_A_0], _coconut_data_fields_TestFailed[_coconut_typevar_A_0], _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('error',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        error: T.Any  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #59 (line in Coconut source)
class TestDiscarded(_coconut_union_TestResult[_coconut_typevar_A_0], _coconut.collections.namedtuple("TestDiscarded", ()), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ()  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)



if TYPE_CHECKING:  #54 (line in Coconut source)
    TestResult: _coconut.typing.TypeAlias = _coconut.typing.Union[TestPassed[_coconut_typevar_A_0], TestFailed[_coconut_typevar_A_0], TestDiscarded[_coconut_typevar_A_0]]  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    _coconut_union_TestResult.__union_variants__ = (TestPassed, TestFailed, TestDiscarded)  #54 (line in Coconut source)
    _coconut_union_TestResult.__union__ = _coconut_union_TestResult  #54 (line in Coconut source)
    TestResult = _coconut_union_TestResult  #54 (line in Coconut source)

class Counterexample(_coconut.NamedTuple("Counterexample", [("counterexampleContext", 'Execution'), ("counterexampleError", 'T.Any'), ("counterexampleRun", 'TestRun')])):  #63 (line in Coconut source)
    """
    data Counterexample e
    """  #70 (line in Coconut source)


    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('counterexampleContext', 'counterexampleError', 'counterexampleRun')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        counterexampleContext: Execution  #63 (line in Coconut source)
        counterexampleError: T.Any  #63 (line in Coconut source)
        counterexampleRun: TestRun  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (counterexampleContext, counterexampleError, counterexampleRun,) = _coconut.data_field_getters(3)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('counterexampleContext', 'counterexampleError', 'counterexampleRun'))  #63 (line in Coconut source)

if TYPE_CHECKING:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def resultIsValidShrink(execution: Execution, result: (_coconut.typing.Tuple[TestResult[T.Any], TestRun])) -> IsValidShrink[Counterexample, (_coconut.typing.Tuple[Maybe[T.Any], TestRun])]:  #73 (line in Coconut source)
        """
    resultIsValidShrink :: Execution -> (TestResult e a, TestRun) -> IsValidShrink (Counterexample e) (Maybe a, TestRun)
    """  #73 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #73 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.tuple) and _coconut.len(result) == 2:  #73 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = result[0]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, TestFailed) or _coconut.isinstance(_coconut_exhaustiveness_field_0, TestDiscarded) or _coconut.isinstance(_coconut_exhaustiveness_field_0, TestPassed):  #73 (line in Coconut source)
                    pass  #73 (line in Coconut source)
                else:  #73 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #73 (line in Coconut source)
            else:  #73 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(result, result if not _coconut.isinstance(result, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #73 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((result,)))  #81 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.abc.Sequence) and _coconut.len(result) == 2 and _coconut.bool():  #81 (line in Coconut source)
            _coconut_case_item_0 = result[0]  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, TestFailed)  #81 (line in Coconut source)
            e = _coconut_case_item_0.error  #81 (line in Coconut source)
            _coconut_case_run_0 = result[1]  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)
            return Right(Counterexample(execution, e, _coconut_case_run_0))  #81 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((result,)))  #82 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.abc.Sequence) and _coconut.len(result) == 2 and _coconut.bool():  #82 (line in Coconut source)
            _coconut_case_item_1 = result[0]  # pyright: ignore[reportGeneralTypeIssues]  #82 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, TestDiscarded)  #82 (line in Coconut source)
            _coconut_case_run_1 = result[1]  # pyright: ignore[reportGeneralTypeIssues]  #82 (line in Coconut source)
            return Left((nothing, _coconut_case_run_1))  #82 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((result,)))  #83 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.abc.Sequence) and _coconut.len(result) == 2 and _coconut.bool():  #83 (line in Coconut source)
            _coconut_case_item_2 = result[0]  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, TestPassed)  #83 (line in Coconut source)
            x = _coconut_case_item_2.value  #83 (line in Coconut source)
            _coconut_case_run_2 = result[1]  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
            return Left((Just(x), _coconut_case_run_2))  #83 (line in Coconut source)


        # Properties:


        raise _coconut.NotImplementedError  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    @_coconut_match_params('2 execution, result', {"execution": 'Execution', "result": '(_coconut.typing.Tuple[TestResult[T.Any], TestRun])', "return": 'IsValidShrink[Counterexample, (_coconut.typing.Tuple[Maybe[T.Any], TestRun])]'})  #73 (line in Coconut source)
    def resultIsValidShrink(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
        """
    resultIsValidShrink :: Execution -> (TestResult e a, TestRun) -> IsValidShrink (Counterexample e) (Maybe a, TestRun)
    """  #73 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if not TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #81 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #81 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("execution" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                    _coconut_match_set_name_execution = _coconut_match_args[0]  #81 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #81 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2):  #81 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0[0]  #81 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_match_temp_0[1]  #81 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_1, TestFailed):  #81 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is TestFailed and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, TestFailed, 'TestFailed', 1)  #81 (line in Coconut source)
                            if _coconut_match_temp_2 is not None:  #81 (line in Coconut source)
                                _coconut_match_set_name_e = _coconut_match_temp_2[0]  #81 (line in Coconut source)
                                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                    _coconut_match_check_0 = True  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    execution = _coconut_match_set_name_execution  #81 (line in Coconut source)
                    e = _coconut_match_set_name_e  #81 (line in Coconut source)
                    run = _coconut_match_set_name_run  #81 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #81 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(execution, (TestFailed(e), run))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #81 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(Counterexample(execution, e, run))  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #82 (line in Coconut source)
                if _coconut_match_args_len == 2:  #82 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #82 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2):  #82 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #82 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_match_temp_3[1]  #82 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, TestDiscarded):  #82 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is TestDiscarded and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, TestDiscarded, 'TestDiscarded', 0)  #82 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #82 (line in Coconut source)
                                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                                    _coconut_match_check_0 = True  #82 (line in Coconut source)
                if _coconut_match_check_0:  #82 (line in Coconut source)
                    run = _coconut_match_set_name_run  #82 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #82 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (TestDiscarded(), run))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #82 (line in Coconut source)

                    return _coconut_tail_call_of(Left)((nothing, run))  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #83 (line in Coconut source)
                if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #83 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2):  #83 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #83 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_match_temp_6[1]  #83 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_7, TestPassed):  #83 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is TestPassed and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, TestPassed, 'TestPassed', 1)  #83 (line in Coconut source)
                            if _coconut_match_temp_8 is not None:  #83 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_8[0]  #83 (line in Coconut source)
                                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                    _coconut_match_check_0 = True  #83 (line in Coconut source)
                if _coconut_match_check_0:  #83 (line in Coconut source)
                    x = _coconut_match_set_name_x  #83 (line in Coconut source)
                    run = _coconut_match_set_name_run  #83 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #83 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (TestPassed(x), run))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)

                    return _coconut_tail_call_of(Left)((Just(x), run))  #83 (line in Coconut source)






        if _coconut_match_check_0 is False:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def resultIsValidShrink', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #108 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #114 (line in Coconut source)
if TYPE_CHECKING:  #89 (line in Coconut source)
    class _coconut_data_fields_Property(_coconut.typing.Tuple['_coconut.typing.Callable[[Context, TestRun], Gen[(_coconut.typing.Tuple[TestResult[_coconut_typevar_A_1], TestRun])]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #89 (line in Coconut source)
        __match_args__ = ('run',)  #89 (line in Coconut source)
        def __new__(cls,  #89 (line in Coconut source)
            run: '_coconut.typing.Callable[[Context, TestRun], Gen[(_coconut.typing.Tuple[TestResult[_coconut_typevar_A_1], TestRun])]]'):  #90 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #89 (line in Coconut source)
        @_coconut.property  #89 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[Context, TestRun], Gen[(_coconut.typing.Tuple[TestResult[_coconut_typevar_A_1], TestRun])]]':  #89 (line in Coconut source)
            raise _coconut.NotImplementedError()  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    class _coconut_data_fields_Property(_coconut.NamedTuple("Property", [("run", '_coconut.typing.Callable[[Context, TestRun], Gen[(_coconut.typing.Tuple[TestResult[_coconut_typevar_A_1], TestRun])]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #89 (line in Coconut source)
        __slots__ = ()  #89 (line in Coconut source)
class Property(_coconut_data_fields_Property[_coconut_typevar_A_1],  #89 (line in Coconut source)
    Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #91 (line in Coconut source)
    """
    newtype Property' e a
    type Property = Property' String
    -- a test, which generates values with gen and fails with assert_:
    --
    --  @do
    --  async def prop_reverse() -> Property[Unit]:
    --      xs = await gen(Gen.list(Range.inclusive((0, 100)), Gen.int(Range.inclusive((0, 9)))))
    --      return assert_(P.eq(("twice", reverse(reverse(xs))), ("xs", xs)))
    """  #101 (line in Coconut source)

    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('run',)  #89 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #89 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #89 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        run: _coconut.typing.Callable[[Context, TestRun], Gen[(_coconut.typing.Tuple[TestResult[_coconut_typevar_A_1], TestRun])]]  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #89 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #89 (line in Coconut source)
        __iter_getitem__ = None  #89 (line in Coconut source)

    @staticmethod  #103 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Property[_coconut_typevar_B_0]:  #104 (line in Coconut source)
        return Property(  #104 (line in Coconut source)
            lambda _, run: _Pure((TestPassed(x), run)))  #105 (line in Coconut source)


    def __fmap__(self,  #108 (line in Coconut source)
            func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> Property[_coconut_typevar_B_1]:  #110 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                ctx = run = _coconut.typing.cast(_coconut.typing.Any, None)  #109 (line in Coconut source)
            else:  #108 (line in Coconut source)
                try: ctx = _coconut_lambda_locals_0['ctx'] if 'ctx' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #108 (line in Coconut source)
                except _coconut.NameError: pass  #108 (line in Coconut source)
                try: run = _coconut_lambda_locals_0['run'] if 'run' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #108 (line in Coconut source)
                except _coconut.NameError: pass  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((_over(func, result), after)) for [result, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #110 (line in Coconut source)
            else:  #108 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #108 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)
                    if TYPE_CHECKING:  #108 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut.unmatched  #108 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut.unmatched  #108 (line in Coconut source)
                        result = _coconut.unmatched  #110 (line in Coconut source)
                        after = _coconut.unmatched  #110 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #108 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #108 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #108 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((result, after))', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #108 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #108 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((result, after))', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_9[0]  #108 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_9[1]  #108 (line in Coconut source)
                    if _coconut_match_kwargs:  #108 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((result, after))', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)
                    result = _coconut_match_set_name_result  #108 (line in Coconut source)
                    after = _coconut_match_set_name_after  #108 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #108 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((result, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)
                    return (_over(func, result), after)  #110 (line in Coconut source)

            return _coconut_lambda_0  #108 (line in Coconut source)
        return Property(  #108 (line in Coconut source)
            lambda ctx, run: self.run(ctx, run).__fmap__(  #109 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([((_over(func, result), after)) for [result, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #110 (line in Coconut source)
            (lambda: (lambda: ctx, lambda: run, ))))))  #109 (line in Coconut source)


    def __bind__(self,  #114 (line in Coconut source)
            func: _coconut.typing.Callable[[_coconut_typevar_A_1],  #116 (line in Coconut source)
        Property[_coconut_typevar_B_2]]) -> Property[_coconut_typevar_B_2]:  #114 (line in Coconut source)
        def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                ctx = run = _coconut.typing.cast(_coconut.typing.Any, None)  #115 (line in Coconut source)
            else:  #114 (line in Coconut source)
                try: ctx = _coconut_lambda_locals_1['ctx'] if 'ctx' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #114 (line in Coconut source)
                except _coconut.NameError: pass  #114 (line in Coconut source)
                try: run = _coconut_lambda_locals_1['run'] if 'run' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #114 (line in Coconut source)
                except _coconut.NameError: pass  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_and_then(func, ctx, result, after)) for [result, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #116 (line in Coconut source)
            else:  #114 (line in Coconut source)
                @_coconut_tco  #114 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #114 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
                    if TYPE_CHECKING:  #114 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut.unmatched  #114 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut.unmatched  #114 (line in Coconut source)
                        result = _coconut.unmatched  #116 (line in Coconut source)
                        after = _coconut.unmatched  #116 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #114 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #114 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #114 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((result, after))', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #114 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #114 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((result, after))', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_10[0]  #114 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_10[1]  #114 (line in Coconut source)
                    if _coconut_match_kwargs:  #114 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((result, after))', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
                    result = _coconut_match_set_name_result  #114 (line in Coconut source)
                    after = _coconut_match_set_name_after  #114 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #114 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((result, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)
                    return _coconut_tail_call_of(_and_then)(func, ctx, result, after)  #116 (line in Coconut source)

            return _coconut_lambda_1  #114 (line in Coconut source)
        return Property(  #114 (line in Coconut source)
            lambda ctx, run: delay(lambda: self.run(ctx, run)).__bind__(  #115 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([(_and_then(func, ctx, result, after)) for [result, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: ctx,  #116 (line in Coconut source)
            lambda: run, ))))))  #115 (line in Coconut source)


    @staticmethod  #120 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def __fail__(msg: str) -> Property[T.Any]:  #121 (line in Coconut source)
        return _coconut_tail_call_of(testFailed)(msg)  #121 (line in Coconut source)


    def __repr__(self) -> str:  #123 (line in Coconut source)
        return "<Property>"  #123 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #123 (line in Coconut source)

if TYPE_CHECKING:  #126 (line in Coconut source)
    def _over(func: _coconut.typing.Callable[[T.Any], T.Any], result: TestResult[T.Any]) -> TestResult[T.Any]:  #126 (line in Coconut source)

        if _coconut.isinstance(result, TestPassed):  #128 (line in Coconut source)
            x = result.value  #128 (line in Coconut source)
            return TestPassed(func(x))  #128 (line in Coconut source)
        return result  #129 (line in Coconut source)


else:  #126 (line in Coconut source)
    @_coconut_match_params('0 func, result', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "result": 'TestResult[T.Any]', "return": 'TestResult[T.Any]'})  #126 (line in Coconut source)
    def _over(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #126 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
        if not _coconut_match_check_1:  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #128 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #128 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, TestPassed):  #128 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is TestPassed and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, TestPassed, 'TestPassed', 1)  #128 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #128 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_1 = True  #128 (line in Coconut source)
            if _coconut_match_check_1:  #128 (line in Coconut source)
                func = _coconut_match_set_name_func  #128 (line in Coconut source)
                x = _coconut_match_set_name_x  #128 (line in Coconut source)

                return TestPassed(func(x))  #128 (line in Coconut source)

        if not _coconut_match_check_1:  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #129 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_13  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                result = _coconut_match_set_name_result  #129 (line in Coconut source)

                return result  #129 (line in Coconut source)



        if _coconut_match_check_1 is False:  #126 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _over', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)




if TYPE_CHECKING:  #132 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    def _and_then(func: _coconut.typing.Callable[[T.Any], T.Any], ctx: Context, result: TestResult[T.Any], run: TestRun) -> Gen[T.Any]:  #132 (line in Coconut source)
        """Goes on with a property unless the one before it failed."""  #132 (line in Coconut source)

        if _coconut.isinstance(result, TestPassed):  #140 (line in Coconut source)
            x = result.value  #140 (line in Coconut source)
            return ((asActionOf)(func(x), _example)).run(ctx, run)  #140 (line in Coconut source)
        return _Pure((result, run))  #141 (line in Coconut source)


else:  #132 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    @_coconut_match_params('0 func, ctx, result, run', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "ctx": 'Context', "result": 'TestResult[T.Any]', "run": 'TestRun', "return": 'Gen[T.Any]'})  #132 (line in Coconut source)
    def _and_then(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #132 (line in Coconut source)
        """Goes on with a property unless the one before it failed."""  #132 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #132 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #132 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #132 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #132 (line in Coconut source)
        if not _coconut_match_check_2:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("func" not in _coconut_match_kwargs) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("run" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #140 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[1]  #140 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #140 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("run")  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, TestPassed):  #140 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is TestPassed and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, TestPassed, 'TestPassed', 1)  #140 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_temp_15  #140 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[0]  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_2 = True  #140 (line in Coconut source)
            if _coconut_match_check_2:  #140 (line in Coconut source)
                func = _coconut_match_set_name_func  #140 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #140 (line in Coconut source)
                x = _coconut_match_set_name_x  #140 (line in Coconut source)
                run = _coconut_match_set_name_run  #140 (line in Coconut source)

                return _coconut_tail_call_of(((asActionOf)(func(x), _example)).run)(ctx, run)  #140 (line in Coconut source)

        if not _coconut_match_check_2:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("result" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("run" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("result")  #141 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("run")  #141 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_17  #141 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_18  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_2 = True  #141 (line in Coconut source)
            if _coconut_match_check_2:  #141 (line in Coconut source)
                result = _coconut_match_set_name_result  #141 (line in Coconut source)
                run = _coconut_match_set_name_run  #141 (line in Coconut source)

                return _coconut_tail_call_of(_Pure)((result, run))  #141 (line in Coconut source)



        if _coconut_match_check_2 is False:  #132 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _and_then', _coconut_match_args, _coconut_match_kwargs)  #132 (line in Coconut source)




_example: Property[None] = Property.__pure__(None)  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #147 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def runProperty(prop: Property[_coconut_typevar_A_2], ctx: Context) -> Gen[(_coconut.typing.Tuple[TestResult[_coconut_typevar_A_2], TestRun])]:  #147 (line in Coconut source)
    """
    runProperty :: Property' e a -> Context -> Gen (TestResult e a, TestRun)
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(delay)(lambda: prop.run(ctx, TestRun()))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runProperty)  #147 (line in Coconut source)


def _changing(func: _coconut.typing.Callable[[TestRun], TestRun]) -> Property[None]:  #154 (line in Coconut source)
    return Property(lambda _, run: _Pure((TestPassed(None), func(run))))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changing)  #154 (line in Coconut source)


def testFailed(err: T.Any) -> Property[T.Any]:  #158 (line in Coconut source)
    """
    testFailed :: e -> Property' e a
    """  #161 (line in Coconut source)
    return Property(lambda _, run: _Pure((TestFailed(err), run)))  #162 (line in Coconut source)


#: discard :: Property' e a
#: -- tries again with other values, without counting this test
if not TYPE_CHECKING: _coconut_lazy_annotate_def(testFailed)  #158 (line in Coconut source)


discard: Property[T.Any] = Property(lambda _, run: _Pure((TestDiscarded(), run)))  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def info(msg: str) -> Property[None]:  #170 (line in Coconut source)
    """
    info :: String -> Property' e ()
    -- adds to the log, which is shown if the test fails (or if it's verbose)
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(_logging)((Info(msg),))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(info)  #170 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def _logging(log: Log) -> Property[None]:  #178 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(lambda run: run._replace(runLog=run.runLog + log))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logging)  #178 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def assert_(p: Predicate) -> Property[None]:  #182 (line in Coconut source)
    """
    assert :: Predicate '[] -> Property' String ()
    -- fails if the predicate (see Test.Falsify.Predicate) doesn't hold
    """  #186 (line in Coconut source)
    _coconut_case_match_to_0 = eval(p)  #187 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #188 (line in Coconut source)
    if TYPE_CHECKING:  #188 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #188 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #188 (line in Coconut source)
        err = _coconut.unmatched  #188 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #188 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #188 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_19[0]  #188 (line in Coconut source)
            _coconut_case_match_check_0 = True  #188 (line in Coconut source)
    if _coconut_case_match_check_0:  #188 (line in Coconut source)
        err = _coconut_match_set_name_err  #188 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #188 (line in Coconut source)
        return _coconut_tail_call_of(testFailed)(err)  #189 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #190 (line in Coconut source)
        if TYPE_CHECKING:  #190 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #190 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #190 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #190 (line in Coconut source)
                _coconut_case_match_check_0 = True  #190 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #190 (line in Coconut source)
            return _coconut_tail_call_of(Property.__pure__)(None)  #191 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #187 (line in Coconut source)
        if TYPE_CHECKING:  #187 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #187 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #187 (line in Coconut source)
                _coconut.match_already_handled()  #187 (line in Coconut source)
            else:  #187 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #187 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #187 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(assert_)  #182 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def label(name: str, values: _coconut.typing.Iterable[str]) -> Property[None]:  #194 (line in Coconut source)
    """
    label :: String -> [String] -> Property' e ()
    -- collect, for strs
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(lambda run: run._replace(runLabels=frozendict({  #199 (line in Coconut source)
        **run.runLabels,  #200 (line in Coconut source)
        name: run.runLabels.get(name, frozenset()) | frozenset(values)})))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #194 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def collect(name: str, values: _coconut.typing.Iterable[T.Any]) -> Property[None]:  #205 (line in Coconut source)
    """
    collect :: Show a => String -> [a] -> Property' e ()
    -- labels the test with values, to find out how many tests have each:
    --  after collect("same key", [k1 == k2]), a success says what percentage
    --  of the tests were False and True
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(label)(name, map(show, values))  #212 (line in Coconut source)


#: getContext :: Property' e Context
if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #205 (line in Coconut source)


getContext: Property[Context] = Property(  #216 (line in Coconut source)
    lambda ctx, run: _Pure((TestPassed(ctx), run)))  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #216 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #226 (line in Coconut source)
def sized(func: _coconut.typing.Callable[[ProperFraction], _coconut_typevar_A_3]) -> Property[_coconut_typevar_A_3]:  #221 (line in Coconut source)
    """
    sized :: (ProperFraction -> a) -> Property' e a
    -- what func gives for the part of the tests that have been done already,
    --  such as a range that gets larger
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(getContext.__fmap__)(  #227 (line in Coconut source)
        lambda ctx: func(ProperFraction((ctx.iteration.thisTest - 1) / ctx.static.tests)))  #228 (line in Coconut source)


# Generating:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #221 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #235 (line in Coconut source)

def _generate(  #235 (line in Coconut source)
    describe: _coconut.typing.Callable[[_coconut_typevar_A_4], Maybe[str]],  #236 (line in Coconut source)
    g: Gen[_coconut_typevar_A_4],  #237 (line in Coconut source)
    loc: Maybe[SrcLoc]  #238 (line in Coconut source)
    ) -> Property[_coconut_typevar_A_4]:  #239 (line in Coconut source)
    return Property(lambda _, run: g.__fmap__(  #240 (line in Coconut source)
        lambda x: (T.cast(T.Any, TestPassed)(x), run._replace(  #241 (line in Coconut source)
            runLog=maybe(run.runLog, lambda s: (*run.runLog, Generated(loc, s)), describe(x)),  #242 (line in Coconut source)
            runDeterministic=False))))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generate)  #235 (line in Coconut source)


def _caller() -> Maybe[SrcLoc]:  #248 (line in Coconut source)
    """Where in a program a generator is being used."""  #249 (line in Coconut source)
    frame = _calling_frame("prelude.Test.Falsify", _sys._getframe(1))  #250 (line in Coconut source)
    return nothing if frame is None else Just(_location(frame, frame.f_lineno))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caller)  #248 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #254 (line in Coconut source)

@_coconut_tco  #258 (line in Coconut source)
def gen(g: Gen[_coconut_typevar_A_5]) -> Property[_coconut_typevar_A_5]:  #254 (line in Coconut source)
    """
    gen :: (HasCallStack, Show a) => Gen a -> Property' e a
    -- generates a value, and logs it
    """  #258 (line in Coconut source)
    loc = _caller()  #259 (line in Coconut source)
    return _coconut_tail_call_of(_generate)((lambda x: Just(show(x))), g, loc)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gen)  #254 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #267 (line in Coconut source)
def genWith(describe: _coconut.typing.Callable[[_coconut_typevar_A_6], Maybe[str]], g: Gen[_coconut_typevar_A_6]) -> Property[_coconut_typevar_A_6]:  #263 (line in Coconut source)
    """
    genWith :: HasCallStack => (a -> Maybe String) -> Gen a -> Property' e a
    -- gen, with how to show the value (or not to)
    """  #267 (line in Coconut source)
    loc = _caller()  #268 (line in Coconut source)
    return _coconut_tail_call_of(_generate)(describe, g, loc)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genWith)  #263 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #272 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def _quietly(g: Gen[_coconut_typevar_A_7]) -> Property[_coconut_typevar_A_7]:  #272 (line in Coconut source)
    return _coconut_tail_call_of(_generate)(const(nothing), g, nothing)  #272 (line in Coconut source)


# Testing how things shrink:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quietly)  #272 (line in Coconut source)


@do  #278 (line in Coconut source)
@_coconut_lazy_annotated  #279 (line in Coconut source)
async def testShrinking(p: Predicate, prop: Property[None]) -> Property[None]:  #279 (line in Coconut source)
    """
    testShrinking :: Show e => Predicate [e, e] -> Property' e () -> Property' String ()
    -- whether p holds for each error that prop fails with and the next one that
    --  it shrinks to, along some path. Discarded if prop doesn't fail. Haskell's
    --  takes the iteration to run prop in separately, which here is the one
    --  that this runs in.
    """  #286 (line in Coconut source)
    ctx = await getContext  #287 (line in Coconut source)
    return testShrinkingForIteration(ctx.iteration, p, prop)  #288 (line in Coconut source)



@do  #291 (line in Coconut source)
@_coconut_lazy_annotated  #292 (line in Coconut source)
async def testShrinkingForIteration(  #292 (line in Coconut source)
    iteration: Iteration,  #293 (line in Coconut source)
    p: Predicate,  #294 (line in Coconut source)
    prop: Property[None]  #295 (line in Coconut source)
    ) -> Property[None]:  #296 (line in Coconut source)
    """
    testShrinkingForIteration :: Show e => Iteration -> Predicate [e, e] -> Property' e () -> Property' String ()
    """  #299 (line in Coconut source)
    ctx = await getContext  #300 (line in Coconut source)
    tree = await _quietly(toShrinkTreeWithContext(  #301 (line in Coconut source)
        False, lambda execution: runProperty(prop, Context(ctx.static, iteration, execution))))  #302 (line in Coconut source)
    if TYPE_CHECKING:  #304 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(resultIsValidShrink(execution, result)) for [execution, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #305 (line in Coconut source)
    else:  #304 (line in Coconut source)
        @_coconut_tco  #304 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #304 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #304 (line in Coconut source)
            if TYPE_CHECKING:  #304 (line in Coconut source)
                _coconut_match_set_name_execution = _coconut.unmatched  #304 (line in Coconut source)
                _coconut_match_set_name_result = _coconut.unmatched  #304 (line in Coconut source)
                execution = _coconut.unmatched  #305 (line in Coconut source)
                result = _coconut.unmatched  #305 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #305 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #304 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #304 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((execution, result))', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_args[0]  #304 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2)):  #304 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((execution, result))', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)
            _coconut_match_set_name_execution = _coconut_match_temp_21[0]  #304 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_21[1]  #304 (line in Coconut source)
            if _coconut_match_kwargs:  #304 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((execution, result))', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)
            execution = _coconut_match_set_name_execution  #304 (line in Coconut source)
            result = _coconut_match_set_name_result  #304 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #304 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((execution, result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #304 (line in Coconut source)
            return _coconut_tail_call_of(resultIsValidShrink)(execution, result)  #305 (line in Coconut source)

    way: Either[(_coconut.typing.Tuple[Maybe[T.Any], TestRun]), T.Any] = await _quietly(  #304 (line in Coconut source)
        path((((lambda _coconut_lambda_arg_0: ([(resultIsValidShrink(execution, result)) for [execution, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), tree))  #305 (line in Coconut source)
    _coconut_case_match_to_1 = way  #307 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #308 (line in Coconut source)
    if TYPE_CHECKING:  #308 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #308 (line in Coconut source)
        _coconut_match_set_name_result = _coconut.unmatched  #308 (line in Coconut source)
        result = _coconut.unmatched  #308 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #308 (line in Coconut source)
        _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
        if _coconut_match_temp_22 is not None:  #308 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_temp_22[0]  #308 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 2):  #308 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_23[0]  #308 (line in Coconut source)
                _coconut_case_match_check_1 = True  #308 (line in Coconut source)
    if _coconut_case_match_check_1:  #308 (line in Coconut source)
        result = _coconut_match_set_name_result  #308 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #308 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((result, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #308 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #308 (line in Coconut source)
        return pure(None) if (isinstance)(result, Just) else discard  #309 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #310 (line in Coconut source)
        if TYPE_CHECKING:  #310 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #310 (line in Coconut source)
            _coconut_match_set_name_examples = _coconut.unmatched  #310 (line in Coconut source)
            examples = _coconut.unmatched  #310 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #310 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #310 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #310 (line in Coconut source)
                _coconut_match_set_name_examples = _coconut_match_temp_24[0]  #310 (line in Coconut source)
                _coconut_case_match_check_1 = True  #310 (line in Coconut source)
        if _coconut_case_match_check_1:  #310 (line in Coconut source)
            examples = _coconut_match_set_name_examples  #310 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #310 (line in Coconut source)
            return _check_steps(p, list(toList(examples)))  #311 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #307 (line in Coconut source)
        if TYPE_CHECKING:  #307 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #307 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #307 (line in Coconut source)
                _coconut.match_already_handled()  #307 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #307 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #307 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_match_to_1))[0]  #307 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #307 (line in Coconut source)
                    _coconut.match_already_handled()  #307 (line in Coconut source)
                else:  #307 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #307 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #307 (line in Coconut source)
            else:  #307 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #307 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #307 (line in Coconut source)
            assert not _coconut.isinstance(way, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #307 (line in Coconut source)


def _check_steps(p: Predicate, examples: _coconut.typing.Sequence[Counterexample]) -> Property[None]:  #314 (line in Coconut source)
    return next((  #315 (line in Coconut source)
            mapM_(ident, [  #317 (line in Coconut source)
                info("Before shrinking:"),  #318 (line in Coconut source)
                _logging(x.counterexampleRun.runLog),  #319 (line in Coconut source)
                info("After shrinking:"),  #320 (line in Coconut source)
                _logging(y.counterexampleRun.runLog),  #321 (line in Coconut source)
                testFailed(result.x)])  #322 (line in Coconut source)
            for x, y in windowsof(2, examples)  #324 (line in Coconut source)
            for result in [eval(  #325 (line in Coconut source)
                p(original=x.counterexampleError, shrunk=y.counterexampleError)),] if  #326 (line in Coconut source)
            (isinstance)(result, Left)),  #328 (line in Coconut source)
        Property.__pure__(None))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_steps)  #314 (line in Coconut source)


@do  #334 (line in Coconut source)
@_coconut_lazy_annotated  #335 (line in Coconut source)
async def testMinimum(p: Predicate, prop: Property[None]) -> Property[None]:  #335 (line in Coconut source)
    """
    testMinimum :: Show e => Predicate '[e] -> Property' e () -> Property' String ()
    -- whether p holds for the error that prop fails with in the end, after
    --  shrinking. Discarded if prop doesn't fail.
    """  #340 (line in Coconut source)
    ctx = await getContext  #341 (line in Coconut source)
    return testMinimumForIteration(ctx.iteration, p, prop)  #342 (line in Coconut source)



@do  #345 (line in Coconut source)
@_coconut_lazy_annotated  #346 (line in Coconut source)
async def testMinimumForIteration(  #346 (line in Coconut source)
    iteration: Iteration,  #347 (line in Coconut source)
    p: Predicate,  #348 (line in Coconut source)
    prop: Property[None]  #349 (line in Coconut source)
    ) -> Property[None]:  #350 (line in Coconut source)
    """
    testMinimumForIteration :: Show e => Iteration -> Predicate '[e] -> Property' e () -> Property' String ()
    """  #353 (line in Coconut source)
    ctx = await getContext  #354 (line in Coconut source)
    tree = await _quietly(captureLocalTree)  #355 (line in Coconut source)
    (result, run), smaller = runGen(  #356 (line in Coconut source)
        runProperty(prop, Context(ctx.static, iteration, Initial())), tree)  #357 (line in Coconut source)
    _coconut_case_match_to_2 = result  #359 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #360 (line in Coconut source)
    if TYPE_CHECKING:  #360 (line in Coconut source)
        _coconut_match_set_name_e = _coconut.unmatched  #360 (line in Coconut source)
        e = _coconut.unmatched  #360 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, TestFailed):  #360 (line in Coconut source)
        _coconut_match_temp_25 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is TestFailed and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, TestFailed, 'TestFailed', 1)  #360 (line in Coconut source)
        if _coconut_match_temp_25 is not None:  #360 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_25[0]  #360 (line in Coconut source)
            _coconut_case_match_check_2 = True  #360 (line in Coconut source)
    if _coconut_case_match_check_2:  #360 (line in Coconut source)
        e = _coconut_match_set_name_e  #360 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #360 (line in Coconut source)
        return _check_minimum(p, explain(  #361 (line in Coconut source)
            ctx.static,  #362 (line in Coconut source)
            iteration,  #363 (line in Coconut source)
            prop,  #364 (line in Coconut source)
            tree,  #365 (line in Coconut source)
            (Counterexample(Initial(), e, run), smaller)))  #366 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #368 (line in Coconut source)
        return discard  #369 (line in Coconut source)



@_coconut_tco  #372 (line in Coconut source)
def explain(  #372 (line in Coconut source)
    static: Static,  #373 (line in Coconut source)
    iteration: Iteration,  #374 (line in Coconut source)
    prop: Property[T.Any],  #375 (line in Coconut source)
    tree: T.Any,  #376 (line in Coconut source)
    found: (_coconut.typing.Tuple[Counterexample, _coconut.typing.Iterable[T.Any]])  #377 (line in Coconut source)
    ) -> ShrinkExplanation[Counterexample, (_coconut.typing.Tuple[Maybe[T.Any], TestRun])]:  #378 (line in Coconut source)
    """How a property's counterexample shrinks."""  #379 (line in Coconut source)
    return _coconut_tail_call_of(shrinkFrom)(  #380 (line in Coconut source)
        static,  #381 (line in Coconut source)
        iteration,  #382 (line in Coconut source)
        lambda ctx: runProperty(prop, ctx).__fmap__(_coconut_partial(resultIsValidShrink, ctx.execution)),  #383 (line in Coconut source)
        tree,  #384 (line in Coconut source)
        found)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explain)  #372 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def _check_minimum(  #389 (line in Coconut source)
    p: Predicate,  #390 (line in Coconut source)
    explanation: ShrinkExplanation[Counterexample, (_coconut.typing.Tuple[Maybe[T.Any], TestRun])]  #391 (line in Coconut source)
    ) -> Property[None]:  #392 (line in Coconut source)
    example, rejected = shrinkOutcome(explanation)  #393 (line in Coconut source)
    _coconut_case_match_to_3 = eval(p(minimum=example.counterexampleError))  #394 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #395 (line in Coconut source)
    if TYPE_CHECKING:  #395 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #395 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #395 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #395 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #395 (line in Coconut source)
            _coconut_case_match_check_3 = True  #395 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #395 (line in Coconut source)
        return _coconut_tail_call_of(mapM_)(info, [  #396 (line in Coconut source)
            "Shrink history:",  #397 (line in Coconut source)
            *(show(x.counterexampleError) for x in shrinkHistory(explanation))])  #398 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #400 (line in Coconut source)
        if TYPE_CHECKING:  #400 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #400 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #400 (line in Coconut source)
            err = _coconut.unmatched  #400 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #400 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #400 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #400 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_27[0]  #400 (line in Coconut source)
                _coconut_case_match_check_3 = True  #400 (line in Coconut source)
        if _coconut_case_match_check_3:  #400 (line in Coconut source)
            err = _coconut_match_set_name_err  #400 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #400 (line in Coconut source)
            runs = [run for _, run in maybe([], ident, rejected)]  #401 (line in Coconut source)
            return _coconut_tail_call_of(_logging((  #402 (line in Coconut source)
                *example.counterexampleRun.runLog,  #403 (line in Coconut source)
                *([Info("\nLogs for rejected potential next shrinks:"),] if runs else []), *(  #404 (line in Coconut source)
                    entry for i, run in enumerate(runs)  #406 (line in Coconut source)
                    for entry in (Info(f"\n** Rejected run {i}"), *run.runLog))  #407 (line in Coconut source)
                )).__bind__)(lambda _: testFailed(err))  #409 (line in Coconut source)


    # Testing generators:


    if _coconut_case_match_check_3 is False:  #394 (line in Coconut source)
        if TYPE_CHECKING:  #394 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #394 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #394 (line in Coconut source)
                _coconut.match_already_handled()  #394 (line in Coconut source)
            else:  #394 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #394 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #394 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_minimum)  #389 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #415 (line in Coconut source)

@_coconut_tco  #419 (line in Coconut source)
def testGen(p: Predicate, g: Gen[_coconut_typevar_A_8]) -> Property[None]:  #415 (line in Coconut source)
    """
    testGen :: Show a => Predicate '[a] -> Gen a -> Property' String ()
    -- whether p holds for what g generates
    """  #419 (line in Coconut source)
    return _coconut_tail_call_of(testGen_)(lambda x: eval(p(generated=x)), g)  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testGen)  #415 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #423 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #423 (line in Coconut source)

def testGen_(check: _coconut.typing.Callable[[_coconut_typevar_A_9], Either[T.Any, _coconut_typevar_B_3]], g: Gen[_coconut_typevar_A_9]) -> Property[_coconut_typevar_B_3]:  #423 (line in Coconut source)
    """
    testGen' :: (a -> Either e b) -> Gen a -> Property' e b
    """  #426 (line in Coconut source)
    return Property(lambda _, run: g.__fmap__(  #427 (line in Coconut source)
        lambda x: (_checked(check(x)), run._replace(runDeterministic=False))))  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testGen_)  #423 (line in Coconut source)


if TYPE_CHECKING:  #432 (line in Coconut source)
    def _checked(result: Either[T.Any, T.Any]) -> TestResult[T.Any]:  #432 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #432 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #432 (line in Coconut source)
                pass  #432 (line in Coconut source)
            else:  #432 (line in Coconut source)
                _coconut.match_must_be_total(result)  #432 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #434 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #435 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #434 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #434 (line in Coconut source)
            return TestFailed(e)  #434 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #435 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #435 (line in Coconut source)
            return TestPassed(x)  #435 (line in Coconut source)


        raise _coconut.NotImplementedError  #432 (line in Coconut source)
else:  #432 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[T.Any, T.Any]', "return": 'TestResult[T.Any]'})  #432 (line in Coconut source)
    def _checked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #432 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #432 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #432 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #432 (line in Coconut source)
        if not _coconut_match_check_3:  #434 (line in Coconut source)
            if _coconut_match_args_len == 1:  #434 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #434 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #434 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Left, 'Left', 1)  # type: _coconut_matched_fields  #434 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #434 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_29[0]  #434 (line in Coconut source)
                        if not _coconut_match_kwargs:  #434 (line in Coconut source)
                            _coconut_match_check_3 = True  #434 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #434 (line in Coconut source)
                        _coconut_match_check_3 = None  #434 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_28, Left, 'Left', 1, ())  #434 (line in Coconut source)
            if _coconut_match_check_3:  #434 (line in Coconut source)
                e = _coconut_match_set_name_e  #434 (line in Coconut source)

                return TestFailed(e)  #434 (line in Coconut source)

        if not _coconut_match_check_3:  #435 (line in Coconut source)
            if _coconut_match_args_len == 1:  #435 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #435 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #435 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Right, 'Right', 1)  # type: _coconut_matched_fields  #435 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #435 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[0]  #435 (line in Coconut source)
                        if not _coconut_match_kwargs:  #435 (line in Coconut source)
                            _coconut_match_check_3 = True  #435 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #435 (line in Coconut source)
                        _coconut_match_check_3 = None  #435 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_30, Right, 'Right', 1, ())  #435 (line in Coconut source)
            if _coconut_match_check_3:  #435 (line in Coconut source)
                x = _coconut_match_set_name_x  #435 (line in Coconut source)

                return TestPassed(x)  #435 (line in Coconut source)



        if not _coconut_match_check_3:  #432 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _checked', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #432 (line in Coconut source)




_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #438 (line in Coconut source)

@_coconut_tco  #443 (line in Coconut source)
def testShrinkingOfGen(p: Predicate, g: Gen[_coconut_typevar_A_10]) -> Property[None]:  #438 (line in Coconut source)
    """
    testShrinkingOfGen :: Show a => Predicate [a, a] -> Gen a -> Property' String ()
    -- whether p holds for each value of g and the next one that it could
    --  shrink to
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(testShrinking)(p, testGen_(Left, g))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testShrinkingOfGen)  #438 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #447 (line in Coconut source)

@_coconut_tco  #454 (line in Coconut source)
def testShrinkingOfGenForIteration(  #447 (line in Coconut source)
    iteration: Iteration,  #448 (line in Coconut source)
    p: Predicate,  #449 (line in Coconut source)
    g: Gen[_coconut_typevar_A_11]  #450 (line in Coconut source)
    ) -> Property[None]:  #451 (line in Coconut source)
    """
    testShrinkingOfGenForIteration :: Show a => Iteration -> Predicate [a, a] -> Gen a -> Property' String ()
    """  #454 (line in Coconut source)
    return _coconut_tail_call_of(testShrinkingForIteration)(iteration, p, testGen_(Left, g))  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testShrinkingOfGenForIteration)  #447 (line in Coconut source)


__all__ = [  #458 (line in Coconut source)
    "LogEntry",  #459 (line in Coconut source)
    "Generated",  #460 (line in Coconut source)
    "Info",  #461 (line in Coconut source)
    "Log",  #462 (line in Coconut source)
    "TestRun",  #463 (line in Coconut source)
    "TestResult",  #464 (line in Coconut source)
    "TestPassed",  #465 (line in Coconut source)
    "TestFailed",  #466 (line in Coconut source)
    "TestDiscarded",  #467 (line in Coconut source)
    "Counterexample",  #468 (line in Coconut source)
    "resultIsValidShrink",  #469 (line in Coconut source)
    "Property",  #470 (line in Coconut source)
    "runProperty",  #471 (line in Coconut source)
    "testFailed",  #472 (line in Coconut source)
    "discard",  #473 (line in Coconut source)
    "info",  #474 (line in Coconut source)
    "assert_",  #475 (line in Coconut source)
    "label",  #476 (line in Coconut source)
    "collect",  #477 (line in Coconut source)
    "getContext",  #478 (line in Coconut source)
    "sized",  #479 (line in Coconut source)
    "gen",  #480 (line in Coconut source)
    "genWith",  #481 (line in Coconut source)
    "testShrinking",  #482 (line in Coconut source)
    "testShrinkingForIteration",  #483 (line in Coconut source)
    "testMinimum",  #484 (line in Coconut source)
    "testMinimumForIteration",  #485 (line in Coconut source)
    "explain",  #486 (line in Coconut source)
    "testGen",  #487 (line in Coconut source)
    "testGen_",  #488 (line in Coconut source)
    "testShrinkingOfGen",  #489 (line in Coconut source)
    "testShrinkingOfGenForIteration"]  #490 (line in Coconut source)
