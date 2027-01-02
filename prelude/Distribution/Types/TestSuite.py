#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2cc3b787

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/TestSuite.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.TestSuite: a test suite of a package.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Distribution.ModuleName import ModuleName  #7 (line in Coconut source)
from prelude.Distribution.Types.BuildInfo import BuildInfo  #8 (line in Coconut source)
from prelude.Distribution.Types.BuildInfo import emptyBuildInfo  #8 (line in Coconut source)
from prelude.Distribution.Types.TestSuiteInterface import TestSuiteExeV10  #9 (line in Coconut source)
from prelude.Distribution.Types.TestSuiteInterface import TestSuiteInterface  #9 (line in Coconut source)
from prelude.Distribution.Types.TestSuiteInterface import TestSuiteLibV09  #9 (line in Coconut source)
from prelude.Distribution.Types.TestSuiteInterface import TestSuiteUnsupported  #9 (line in Coconut source)
from prelude.Distribution.Types.TestType import TestType  #15 (line in Coconut source)
from prelude.Distribution.Types.TestType import TestTypeExe  #15 (line in Coconut source)
from prelude.Distribution.Types.TestType import TestTypeLib  #15 (line in Coconut source)
from prelude.Distribution.Types.TestType import TestTypeUnknown  #15 (line in Coconut source)
from prelude.Distribution.Types.UnqualComponentName import UnqualComponentName  #21 (line in Coconut source)
from prelude.Distribution.Types.UnqualComponentName import combineNames  #21 (line in Coconut source)
from prelude.Distribution.Types.Version import nullVersion  #25 (line in Coconut source)
from prelude.base.classes import mappend  #26 (line in Coconut source)
from prelude.base.deriving import Ord  #27 (line in Coconut source)
from prelude.base.deriving import Read  #27 (line in Coconut source)
from prelude.base.deriving import deriving  #27 (line in Coconut source)

_NONE: T.Any = []  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)
_UNNAMED = UnqualComponentName("")  #30 (line in Coconut source)


@deriving(Ord, Read)  #33 (line in Coconut source)
class TestSuite(_coconut.NamedTuple("TestSuite", [("testName", 'UnqualComponentName'), ("testInterface", 'TestSuiteInterface'), ("testBuildInfo", 'BuildInfo'), ("testCodeGenerators", '_coconut.typing.Sequence[str]')])):  #34 (line in Coconut source)
    """
    data TestSuite = TestSuite
        { testName :: UnqualComponentName, testInterface :: TestSuiteInterface
        , testBuildInfo :: BuildInfo, testCodeGenerators :: [String] }
        deriving (Eq, Ord, Show, Read)
    """  #47 (line in Coconut source)

    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('testName', 'testInterface', 'testBuildInfo', 'testCodeGenerators')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        testName: UnqualComponentName  #34 (line in Coconut source)
        testInterface: TestSuiteInterface  #34 (line in Coconut source)
        testBuildInfo: BuildInfo  #34 (line in Coconut source)
        testCodeGenerators: _coconut.typing.Sequence[str]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (testName, testInterface, testBuildInfo, testCodeGenerators,) = _coconut.data_field_getters(4)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    def __new__(cls,  #34 (line in Coconut source)
        testName: UnqualComponentName=_UNNAMED,  #35 (line in Coconut source)
        testInterface: TestSuiteInterface=TestSuiteUnsupported(  #36 (line in Coconut source)
            TestTypeUnknown("", nullVersion)),  #37 (line in Coconut source)
        testBuildInfo: BuildInfo=emptyBuildInfo,  #39 (line in Coconut source)
        testCodeGenerators: _coconut.typing.Sequence[str]=_NONE):  #40 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (testName, testInterface, testBuildInfo, testCodeGenerators))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #34 (line in Coconut source)
        _field_defaults = {"testName": __new__.__defaults__[0], "testInterface": __new__.__defaults__[1], "testBuildInfo": __new__.__defaults__[2], "testCodeGenerators": __new__.__defaults__[3]}  #34 (line in Coconut source)
    __record_syntax__ = True  #49 (line in Coconut source)

    @_coconut_tco  #51 (line in Coconut source)
    def __mappend__(self, other: TestSuite) -> TestSuite:  #51 (line in Coconut source)
        return _coconut_tail_call_of(TestSuite)(  #52 (line in Coconut source)
            combineNames(self.testName, other.testName, _UNNAMED, "test"),  #53 (line in Coconut source)
            mappend(self.testInterface, other.testInterface),  #54 (line in Coconut source)
            mappend(self.testBuildInfo, other.testBuildInfo),  #55 (line in Coconut source)
            [*self.testCodeGenerators, *other.testCodeGenerators])  #56 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def __mempty__() -> TestSuite:  #60 (line in Coconut source)
        return _coconut_tail_call_of(TestSuite)()  #60 (line in Coconut source)


    #: emptyTestSuite :: TestSuite

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('testName', 'testInterface', 'testBuildInfo', 'testCodeGenerators'))  #60 (line in Coconut source)

emptyTestSuite = TestSuite()  #64 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def testType(test: TestSuite) -> TestType:  #67 (line in Coconut source)
    """
    testType :: TestSuite -> TestType
    """  #70 (line in Coconut source)
    _coconut_case_match_to_0 = test.testInterface  #71 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
    if TYPE_CHECKING:  #72 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #72 (line in Coconut source)
        _coconut_match_set_name_version = _coconut.unmatched  #72 (line in Coconut source)
        version = _coconut.unmatched  #72 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, TestSuiteExeV10 if TYPE_CHECKING or _coconut_type(TestSuiteExeV10) is _coconut_type else _coconut_checkable(TestSuiteExeV10)):  #72 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, TestSuiteExeV10, 'TestSuiteExeV10', 2)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #72 (line in Coconut source)
            _coconut_match_set_name_version = _coconut_match_temp_0[0]  #72 (line in Coconut source)
            _coconut_case_match_check_0 = True  #72 (line in Coconut source)
    if _coconut_case_match_check_0:  #72 (line in Coconut source)
        version = _coconut_match_set_name_version  #72 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #72 (line in Coconut source)
        return _coconut_tail_call_of(TestTypeExe)(version)  #72 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #73 (line in Coconut source)
            _coconut_match_set_name_version = _coconut.unmatched  #73 (line in Coconut source)
            version = _coconut.unmatched  #73 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, TestSuiteLibV09 if TYPE_CHECKING or _coconut_type(TestSuiteLibV09) is _coconut_type else _coconut_checkable(TestSuiteLibV09)):  #73 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, TestSuiteLibV09, 'TestSuiteLibV09', 2)  # type: _coconut_matched_fields  #73 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #73 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_temp_1[0]  #73 (line in Coconut source)
                _coconut_case_match_check_0 = True  #73 (line in Coconut source)
        if _coconut_case_match_check_0:  #73 (line in Coconut source)
            version = _coconut_match_set_name_version  #73 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #73 (line in Coconut source)
            return _coconut_tail_call_of(TestTypeLib)(version)  #73 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #74 (line in Coconut source)
        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #74 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut.unmatched  #74 (line in Coconut source)
            kind = _coconut.unmatched  #74 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, TestSuiteUnsupported if TYPE_CHECKING or _coconut_type(TestSuiteUnsupported) is _coconut_type else _coconut_checkable(TestSuiteUnsupported)):  #74 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, TestSuiteUnsupported, 'TestSuiteUnsupported', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #74 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_2[0]  #74 (line in Coconut source)
                _coconut_case_match_check_0 = True  #74 (line in Coconut source)
        if _coconut_case_match_check_0:  #74 (line in Coconut source)
            kind = _coconut_match_set_name_kind  #74 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
            return kind  #74 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #71 (line in Coconut source)
        if TYPE_CHECKING:  #71 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #71 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(TestSuiteExeV10, 2)[0] or TestSuiteExeV10) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(TestSuiteLibV09, 2)[0] or TestSuiteLibV09) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(TestSuiteUnsupported, 1)[0] or TestSuiteUnsupported):  #71 (line in Coconut source)
                _coconut.match_already_handled()  #71 (line in Coconut source)
            else:  #71 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #71 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #71 (line in Coconut source)

    raise _coconut_MatchError('match test.testInterface:', _coconut_case_match_to_0)  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(testType)  #67 (line in Coconut source)


def testModules(test: TestSuite) -> _coconut.typing.Sequence[ModuleName]:  #77 (line in Coconut source)
    """
    testModules :: TestSuite -> [ModuleName]
    """  #80 (line in Coconut source)
    return [*_interface_modules(test.testInterface), *test.testBuildInfo.otherModules]  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testModules)  #77 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    def _interface_modules(interface: TestSuiteInterface) -> _coconut.typing.Sequence[ModuleName]:  #84 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TestSuiteLibV09, 'TestSuiteLibV09', 2)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        if _coconut.isinstance(interface, TestSuiteLibV09):  #86 (line in Coconut source)
            module = _coconut.data_fields_tuple(_coconut.fields_of(TestSuiteLibV09)(interface))[1]  #86 (line in Coconut source)
            return [module,]  #86 (line in Coconut source)
        return []  #87 (line in Coconut source)


else:  #84 (line in Coconut source)
    @_coconut_match_params('1 interface', {"interface": 'TestSuiteInterface', "return": '_coconut.typing.Sequence[ModuleName]'})  #84 (line in Coconut source)
    def _interface_modules(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, TestSuiteLibV09 if TYPE_CHECKING or _coconut_type(TestSuiteLibV09) is _coconut_type else _coconut_checkable(TestSuiteLibV09)):  #86 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, TestSuiteLibV09, 'TestSuiteLibV09', 2)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_module = _coconut_match_temp_4[1]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #86 (line in Coconut source)
                        _coconut_match_check_0 = None  #86 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, TestSuiteLibV09, 'TestSuiteLibV09', 2, ())  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                module = _coconut_match_set_name_module  #86 (line in Coconut source)

                return [module,]  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                    _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)

                return []  #87 (line in Coconut source)



        if not _coconut_match_check_0:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _interface_modules', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #84 (line in Coconut source)




def testModulesAutogen(test: TestSuite) -> _coconut.typing.Sequence[ModuleName]:  #90 (line in Coconut source)
    """
    testModulesAutogen :: TestSuite -> [ModuleName]
    """  #93 (line in Coconut source)
    return test.testBuildInfo.autogenModules  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testModulesAutogen)  #90 (line in Coconut source)


__all__ = [  #97 (line in Coconut source)
    "emptyTestSuite",  #98 (line in Coconut source)
    "testModules",  #99 (line in Coconut source)
    "testModulesAutogen",  #100 (line in Coconut source)
    "TestSuite",  #101 (line in Coconut source)
    "testType"]  #102 (line in Coconut source)
