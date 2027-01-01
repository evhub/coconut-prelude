#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe04bec42

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/Tasty/DejaFu.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.DejaFu: tests of concurrent programs for tasty (the tasty-dejafu
package).

    main = defaultMain(testAuto("my program", program))

testProgram makes a test that looks for exceptions and deadlocks, and that
--memory-model and --way change.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Options.Applicative import Parser  #15 (line in Coconut source)
from prelude.Options.Applicative import metavar  #15 (line in Coconut source)
from prelude.System.Random import mkStdGen  #16 (line in Coconut source)
from prelude.Test.DejaFu import MemType  #17 (line in Coconut source)
from prelude.Test.DejaFu import PartialStoreOrder  #17 (line in Coconut source)
from prelude.Test.DejaFu import Program  #17 (line in Coconut source)
from prelude.Test.DejaFu import ProPredicate  #17 (line in Coconut source)
from prelude.Test.DejaFu import SequentialConsistency  #17 (line in Coconut source)
from prelude.Test.DejaFu import Settings  #17 (line in Coconut source)
from prelude.Test.DejaFu import TotalStoreOrder  #17 (line in Coconut source)
from prelude.Test.DejaFu import Way  #17 (line in Coconut source)
from prelude.Test.DejaFu import _AUTO  #17 (line in Coconut source)
from prelude.Test.DejaFu import _run_tests  #17 (line in Coconut source)
from prelude.Test.DejaFu import defaultMemType  #17 (line in Coconut source)
from prelude.Test.DejaFu import defaultSettings  #17 (line in Coconut source)
from prelude.Test.DejaFu import defaultWay  #17 (line in Coconut source)
from prelude.Test.DejaFu import fromWayAndMemType  #17 (line in Coconut source)
from prelude.Test.DejaFu import randomly  #17 (line in Coconut source)
from prelude.Test.DejaFu import representative  #17 (line in Coconut source)
from prelude.Test.DejaFu import successful  #17 (line in Coconut source)
from prelude.Test.DejaFu.Refinement import _show_failed  #36 (line in Coconut source)
from prelude.Test.DejaFu.Refinement import checkFor  #36 (line in Coconut source)
from prelude.Test.HUnit.DejaFu import _explain  #37 (line in Coconut source)
from prelude.Test.Tasty import testGroup  #38 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #39 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #39 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #39 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #39 (line in Coconut source)
from prelude.Test.Tasty.Options import mkOptionCLParser  #39 (line in Coconut source)
from prelude.Test.Tasty.Providers import IsTest  #42 (line in Coconut source)
from prelude.Test.Tasty.Providers import Progress  #42 (line in Coconut source)
from prelude.Test.Tasty.Providers import Result as TestResult  #42 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestName  #42 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestTree  #42 (line in Coconut source)
from prelude.Test.Tasty.Providers import singleTest  #42 (line in Coconut source)
from prelude.Test.Tasty.Providers import testFailed  #42 (line in Coconut source)
from prelude.Test.Tasty.Providers import testPassed  #42 (line in Coconut source)


# Options:


_MEMORY_MODELS: T.Dict[str, MemType] = {  #57 (line in Coconut source)
    "SC": SequentialConsistency(),  #58 (line in Coconut source)
    "TSO": TotalStoreOrder(),  #59 (line in Coconut source)
    "PSO": PartialStoreOrder()}  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)

_WAYS: T.Dict[str, Way] = {  #63 (line in Coconut source)
    "SYSTEMATICALLY": defaultWay, "RANDOMLY": randomly(mkStdGen(42), 100)}  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _named(options: T.Dict[str, T.Any], text: str) -> Maybe[T.Any]:  #68 (line in Coconut source)
    if text.upper() in options:  #69 (line in Coconut source)
        return _coconut_tail_call_of(Just)(options[text.upper()])  #69 (line in Coconut source)
    return nothing  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #68 (line in Coconut source)


class MemoryModel(_coconut.NamedTuple("MemoryModel", [("getMemType", 'MemType')]), IsOption):  #72 (line in Coconut source)
    """
    instance IsOption MemType
    """  #75 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('getMemType',)  #72 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #72 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #72 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        getMemType: MemType  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMemType,) = _coconut.data_field_getters(1)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #72 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #72 (line in Coconut source)
        __iter_getitem__ = None  #72 (line in Coconut source)
    __optionName__ = "memory-model"  #76 (line in Coconut source)
    __optionHelp__ = (  #77 (line in Coconut source)
        'The memory model to use. This should be one of "sc", "tso", or "pso".')  #78 (line in Coconut source)

    @staticmethod  #81 (line in Coconut source)
    def __defaultValue__() -> MemoryModel:  #82 (line in Coconut source)
        return MemoryModel(defaultMemType)  #82 (line in Coconut source)


    @staticmethod  #84 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[MemoryModel]:  #85 (line in Coconut source)
        return _coconut_tail_call_of(_named(_MEMORY_MODELS, text).__fmap__)(MemoryModel)  #86 (line in Coconut source)


    @classmethod  #88 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #89 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("MODEL"))  #89 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMemType',))  #89 (line in Coconut source)

class ExecutionWay(_coconut.NamedTuple("ExecutionWay", [("getWay", 'Way')]), IsOption):  #92 (line in Coconut source)
    """
    instance IsOption Way
    """  #95 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('getWay',)  #92 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        getWay: Way  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getWay,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #92 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #92 (line in Coconut source)
        __iter_getitem__ = None  #92 (line in Coconut source)
    __optionName__ = "way"  #96 (line in Coconut source)
    __optionHelp__ = (  #97 (line in Coconut source)
        'The execution method to use. This should be one of "systematically" or "randomly".')  #98 (line in Coconut source)

    @staticmethod  #101 (line in Coconut source)
    def __defaultValue__() -> ExecutionWay:  #102 (line in Coconut source)
        return ExecutionWay(defaultWay)  #102 (line in Coconut source)


    @staticmethod  #104 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[ExecutionWay]:  #105 (line in Coconut source)
        return _coconut_tail_call_of(_named(_WAYS, text).__fmap__)(ExecutionWay)  #106 (line in Coconut source)


    @classmethod  #108 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser:  #109 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("WAY"))  #109 (line in Coconut source)


    # Tests:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getWay',))  #109 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def _report(problem: str) -> TestResult:  #115 (line in Coconut source)
    if problem:  #116 (line in Coconut source)
        return _coconut_tail_call_of(testFailed)(problem)  #116 (line in Coconut source)
    return _coconut_tail_call_of(testPassed)("")  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #115 (line in Coconut source)


class ConcTest(_coconut.NamedTuple("ConcTest", [("settings", '_coconut.typing.Optional[Settings[T.Any]]'), ("pred", 'ProPredicate[T.Any, T.Any]'), ("program", 'T.Any')]),  #119 (line in Coconut source)
    IsTest):  #123 (line in Coconut source)
    """A test of a program, whose settings are from the options if it has none."""  #124 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('settings', 'pred', 'program')  #119 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #119 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #119 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        settings: _coconut.typing.Optional[Settings[T.Any]]  #119 (line in Coconut source)
        pred: ProPredicate[T.Any, T.Any]  #119 (line in Coconut source)
        program: T.Any  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settings, pred, program,) = _coconut.data_field_getters(3)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #119 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #119 (line in Coconut source)
        __iter_getitem__ = None  #119 (line in Coconut source)
    __testOptions__ = [Option(MemoryModel), Option(ExecutionWay)]  #125 (line in Coconut source)

    @_coconut_tco  #127 (line in Coconut source)
    def __run__(  #127 (line in Coconut source)
        self,  #128 (line in Coconut source)
        options: OptionSet,  #129 (line in Coconut source)
        _report_progress: _coconut.typing.Callable[[Progress], IO[T.Any]]  #130 (line in Coconut source)
        ) -> IO[TestResult]:  #131 (line in Coconut source)
        settings = (fromWayAndMemType(  #132 (line in Coconut source)
            lookupOption(ExecutionWay, options).getWay,  #133 (line in Coconut source)
            lookupOption(MemoryModel, options).getMemType) if  #134 (line in Coconut source)
            (__coconut_none_coalesce_0__ := self.settings) is None else __coconut_none_coalesce_0__)  #132 (line in Coconut source)
        return _coconut_tail_call_of(_run_tests(settings, [self.pred,], self.program).__fmap__)(  #136 (line in Coconut source)
            lambda results: _report(_explain(results[0])))  #137 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settings', 'pred', 'program'))  #136 (line in Coconut source)

class PropTest(_coconut.NamedTuple("PropTest", [("seeds", 'int'), ("values", 'int'), ("prop", 'T.Any'), ("seed_type", 'T.Any')]), IsTest):  #141 (line in Coconut source)
    """A test of a property from Test.DejaFu.Refinement."""  #142 (line in Coconut source)

    __slots__ = ()  #141 (line in Coconut source)
    _coconut_is_data = True  #141 (line in Coconut source)
    __match_args__ = ('seeds', 'values', 'prop', 'seed_type')  #141 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #141 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #141 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #141 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #141 (line in Coconut source)
    def __eq__(self, other):  #141 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #141 (line in Coconut source)
    def __hash__(self):  #141 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        seeds: int  #141 (line in Coconut source)
        values: int  #141 (line in Coconut source)
        prop: T.Any  #141 (line in Coconut source)
        seed_type: T.Any  #141 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #141 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #141 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #141 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #141 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #141 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seeds, values, prop, seed_type,) = _coconut.data_field_getters(4)  #141 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #141 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #141 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #141 (line in Coconut source)
        __iter_getitem__ = None  #141 (line in Coconut source)

    @_coconut_tco  #144 (line in Coconut source)
    def __run__(  #144 (line in Coconut source)
        self,  #145 (line in Coconut source)
        _options: OptionSet,  #146 (line in Coconut source)
        _report_progress: _coconut.typing.Callable[[Progress], IO[T.Any]]  #147 (line in Coconut source)
        ) -> IO[TestResult]:  #148 (line in Coconut source)
        return _coconut_tail_call_of(checkFor(self.seeds, self.values, self.prop, self.seed_type).__fmap__)(  #149 (line in Coconut source)
            lambda failed: _report(_show_failed(failed.x) if (isinstance)(failed, Just) else ""))  #150 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seeds', 'values', 'prop', 'seed_type'))  #149 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def testProgram(name: TestName, program: Program[T.Any]) -> TestTree:  #154 (line in Coconut source)
    """
    instance IsTest (ConcIO (Maybe String))
    -- a test that a program never deadlocks or raises an exception, by the options' settings
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, ConcTest(None, representative(successful), program))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testProgram)  #154 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #162 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def testDejafusWithSettings(  #162 (line in Coconut source)
    settings: Settings[_coconut_typevar_A_0],  #163 (line in Coconut source)
    name: TestName,  #164 (line in Coconut source)
    tests: T.List[(_coconut.typing.Tuple[TestName, ProPredicate[_coconut_typevar_A_0, T.Any]])],  #165 (line in Coconut source)
    program: Program[_coconut_typevar_A_0]  #166 (line in Coconut source)
    ) -> TestTree:  #167 (line in Coconut source)
    """
    testDejafusWithSettings :: Show b => Settings IO a -> TestName -> [(TestName, ProPredicate a b)]
        -> Program pty IO a -> TestTree
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(testGroup)(name, [  #172 (line in Coconut source)
        testDejafuWithSettings(settings, each, pred, program) for each, pred in tests])  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testDejafusWithSettings)  #162 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #177 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def testDejafus(  #177 (line in Coconut source)
    name: TestName,  #178 (line in Coconut source)
    tests: T.List[(_coconut.typing.Tuple[TestName, ProPredicate[_coconut_typevar_A_1, T.Any]])],  #179 (line in Coconut source)
    program: Program[_coconut_typevar_A_1]  #180 (line in Coconut source)
    ) -> TestTree:  #181 (line in Coconut source)
    """
    testDejafus :: Show b => TestName -> [(TestName, ProPredicate a b)] -> Program pty IO a -> TestTree
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(testDejafusWithSettings)(defaultSettings, name, tests, program)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testDejafus)  #177 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def testDejafusWay(  #188 (line in Coconut source)
    way: Way,  #189 (line in Coconut source)
    memtype: MemType,  #190 (line in Coconut source)
    name: TestName,  #191 (line in Coconut source)
    tests: T.List[(_coconut.typing.Tuple[TestName, ProPredicate[_coconut_typevar_A_2, T.Any]])],  #192 (line in Coconut source)
    program: Program[_coconut_typevar_A_2]  #193 (line in Coconut source)
    ) -> TestTree:  #194 (line in Coconut source)
    """
    testDejafusWay :: Show b => Way -> MemType -> TestName -> [(TestName, ProPredicate a b)]
        -> Program pty IO a -> TestTree
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(testDejafusWithSettings)(fromWayAndMemType(way, memtype), name, tests, program)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testDejafusWay)  #188 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #211 (line in Coconut source)
def testDejafuWithSettings(  #202 (line in Coconut source)
    settings: Settings[_coconut_typevar_A_3],  #203 (line in Coconut source)
    name: TestName,  #204 (line in Coconut source)
    pred: ProPredicate[_coconut_typevar_A_3, T.Any],  #205 (line in Coconut source)
    program: Program[_coconut_typevar_A_3]  #206 (line in Coconut source)
    ) -> TestTree:  #207 (line in Coconut source)
    """
    testDejafuWithSettings :: Show b => Settings IO a -> TestName -> ProPredicate a b
        -> Program pty IO a -> TestTree
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, ConcTest(settings, pred, program))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testDejafuWithSettings)  #202 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #215 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def testDejafu(  #215 (line in Coconut source)
    name: TestName,  #216 (line in Coconut source)
    pred: ProPredicate[_coconut_typevar_A_4, T.Any],  #217 (line in Coconut source)
    program: Program[_coconut_typevar_A_4]  #218 (line in Coconut source)
    ) -> TestTree:  #219 (line in Coconut source)
    """
    testDejafu :: Show b => TestName -> ProPredicate a b -> Program pty IO a -> TestTree
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(testDejafuWithSettings)(defaultSettings, name, pred, program)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testDejafu)  #215 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #226 (line in Coconut source)

@_coconut_tco  #236 (line in Coconut source)
def testDejafuWay(  #226 (line in Coconut source)
    way: Way,  #227 (line in Coconut source)
    memtype: MemType,  #228 (line in Coconut source)
    name: TestName,  #229 (line in Coconut source)
    pred: ProPredicate[_coconut_typevar_A_5, T.Any],  #230 (line in Coconut source)
    program: Program[_coconut_typevar_A_5]  #231 (line in Coconut source)
    ) -> TestTree:  #232 (line in Coconut source)
    """
    testDejafuWay :: Show b => Way -> MemType -> TestName -> ProPredicate a b
        -> Program pty IO a -> TestTree
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(testDejafuWithSettings)(fromWayAndMemType(way, memtype), name, pred, program)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testDejafuWay)  #226 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def testAutoWithSettings(  #240 (line in Coconut source)
    settings: Settings[T.Any],  #241 (line in Coconut source)
    name: TestName,  #242 (line in Coconut source)
    program: Program[T.Any]  #243 (line in Coconut source)
    ) -> TestTree:  #244 (line in Coconut source)
    """
    testAutoWithSettings :: (Eq a, Show a) => Settings IO a -> TestName -> Program pty IO a -> TestTree
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(testDejafusWithSettings)(settings, name, _AUTO, program)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testAutoWithSettings)  #240 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def testAuto(name: TestName, program: Program[T.Any]) -> TestTree:  #251 (line in Coconut source)
    """
    testAuto :: (Eq a, Show a) => TestName -> Program pty IO a -> TestTree
    -- tests that a program never deadlocks or raises an exception, and always has the same result
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(testAutoWithSettings)(defaultSettings, name, program)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testAuto)  #251 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def testAutoWay(  #259 (line in Coconut source)
    way: Way,  #260 (line in Coconut source)
    memtype: MemType,  #261 (line in Coconut source)
    name: TestName,  #262 (line in Coconut source)
    program: Program[T.Any]  #263 (line in Coconut source)
    ) -> TestTree:  #264 (line in Coconut source)
    """
    testAutoWay :: (Eq a, Show a) => Way -> MemType -> TestName -> Program pty IO a -> TestTree
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(testAutoWithSettings)(fromWayAndMemType(way, memtype), name, program)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testAutoWay)  #259 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def testPropertyFor(  #271 (line in Coconut source)
    seeds: int,  #272 (line in Coconut source)
    values: int,  #273 (line in Coconut source)
    name: TestName,  #274 (line in Coconut source)
    prop: T.Any,  #275 (line in Coconut source)
    seed_type: T.Any=None  #276 (line in Coconut source)
    ) -> TestTree:  #277 (line in Coconut source)
    """
    testPropertyFor :: (Testable p, Listable (X p), Eq (X p), Show (X p), Show (O p)) => Int -> Int
        -> TestName -> p -> TestTree
    -- a test of a property from Test.DejaFu.Refinement
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, PropTest(seeds, values, prop, seed_type))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testPropertyFor)  #271 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def testProperty(name: TestName, prop: T.Any, seed_type: T.Any=None) -> TestTree:  #286 (line in Coconut source)
    """
    testProperty :: (Testable p, Listable (X p), Eq (X p), Show (X p), Show (O p)) => TestName -> p
        -> TestTree
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(testPropertyFor)(10, 100, name, prop, seed_type)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testProperty)  #286 (line in Coconut source)


__all__ = [  #294 (line in Coconut source)
    "MemoryModel",  #295 (line in Coconut source)
    "ExecutionWay",  #296 (line in Coconut source)
    "testProgram",  #297 (line in Coconut source)
    "testAuto",  #298 (line in Coconut source)
    "testDejafu",  #299 (line in Coconut source)
    "testDejafus",  #300 (line in Coconut source)
    "testAutoWay",  #301 (line in Coconut source)
    "testDejafuWay",  #302 (line in Coconut source)
    "testDejafusWay",  #303 (line in Coconut source)
    "testAutoWithSettings",  #304 (line in Coconut source)
    "testDejafuWithSettings",  #305 (line in Coconut source)
    "testDejafusWithSettings",  #306 (line in Coconut source)
    "testProperty",  #307 (line in Coconut source)
    "testPropertyFor"]  #308 (line in Coconut source)
