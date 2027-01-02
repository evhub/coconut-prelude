#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc4d3d39a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/Component.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.Component: any component of a package.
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

from prelude.Distribution.Types.Benchmark import Benchmark  #7 (line in Coconut source)
from prelude.Distribution.Types.BuildInfo import BuildInfo  #8 (line in Coconut source)
from prelude.Distribution.Types.ComponentName import CBenchName  #9 (line in Coconut source)
from prelude.Distribution.Types.ComponentName import CExeName  #9 (line in Coconut source)
from prelude.Distribution.Types.ComponentName import CFLibName  #9 (line in Coconut source)
from prelude.Distribution.Types.ComponentName import CLibName  #9 (line in Coconut source)
from prelude.Distribution.Types.ComponentName import CTestName  #9 (line in Coconut source)
from prelude.Distribution.Types.ComponentName import ComponentName  #9 (line in Coconut source)
from prelude.Distribution.Types.Executable import Executable  #17 (line in Coconut source)
from prelude.Distribution.Types.ForeignLib import ForeignLib  #18 (line in Coconut source)
from prelude.Distribution.Types.Library import Library  #19 (line in Coconut source)
from prelude.Distribution.Types.TestSuite import TestSuite  #20 (line in Coconut source)
from prelude.base.classes import mappend  #21 (line in Coconut source)
from prelude.base.types import error  #22 (line in Coconut source)


class _coconut_union_Component(_coconut.union_base):  #25 (line in Coconut source)
    """
    data Component = CLib Library | CFLib ForeignLib | CExe Executable
        | CTest TestSuite | CBench Benchmark
        deriving (Eq, Show)
    """  #30 (line in Coconut source)

    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CLib], _coconut.typing.Type[CFLib], _coconut.typing.Type[CExe], _coconut.typing.Type[CTest], _coconut.typing.Type[CBench]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Component]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('CLib', 'CFLib', 'CExe', 'CTest', 'CBench')  #25 (line in Coconut source)

    if TYPE_CHECKING:  #39 (line in Coconut source)
        @_coconut_tco  #39 (line in Coconut source)
        def __mappend__(self: Component, other: Component) -> Component:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)

            if _coconut.isinstance(self, CLib) and _coconut.isinstance(other, CLib):  #41 (line in Coconut source)
                _coconut_case_a_0 = self.library  #41 (line in Coconut source)
                _coconut_case_b_0 = other.library  #41 (line in Coconut source)
                return CLib(mappend(_coconut_case_a_0, _coconut_case_b_0))  #41 (line in Coconut source)
            if _coconut.isinstance(self, CFLib) and _coconut.isinstance(other, CFLib):  #42 (line in Coconut source)
                _coconut_case_a_1 = self.library  #42 (line in Coconut source)
                _coconut_case_b_1 = other.library  #42 (line in Coconut source)
                return CFLib(mappend(_coconut_case_a_1, _coconut_case_b_1))  #42 (line in Coconut source)
            if _coconut.isinstance(self, CExe) and _coconut.isinstance(other, CExe):  #43 (line in Coconut source)
                _coconut_case_a_2 = self.executable  #43 (line in Coconut source)
                _coconut_case_b_2 = other.executable  #43 (line in Coconut source)
                return CExe(mappend(_coconut_case_a_2, _coconut_case_b_2))  #43 (line in Coconut source)
            if _coconut.isinstance(self, CTest) and _coconut.isinstance(other, CTest):  #44 (line in Coconut source)
                _coconut_case_a_3 = self.test  #44 (line in Coconut source)
                _coconut_case_b_3 = other.test  #44 (line in Coconut source)
                return CTest(mappend(_coconut_case_a_3, _coconut_case_b_3))  #44 (line in Coconut source)
            if _coconut.isinstance(self, CBench) and _coconut.isinstance(other, CBench):  #45 (line in Coconut source)
                _coconut_case_a_4 = self.benchmark  #45 (line in Coconut source)
                _coconut_case_b_4 = other.benchmark  #45 (line in Coconut source)
                return CBench(mappend(_coconut_case_a_4, _coconut_case_b_4))  #45 (line in Coconut source)
            return error("Cannot merge Component")  #46 (line in Coconut source)


    else:  #39 (line in Coconut source)
        @_coconut_tco  #39 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'Component', "return": 'Component'}, classdict=_coconut.locals())  #39 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #39 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #39 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #39 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
            if not _coconut_match_check_0:  #41 (line in Coconut source)
                if _coconut_match_args_len == 2:  #41 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #41 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #41 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_0, CLib)) and (_coconut.isinstance(_coconut_match_temp_1, CLib)):  #41 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is CLib and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, CLib, 'CLib', 1)  #41 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is CLib and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, CLib, 'CLib', 1)  #41 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #41 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_2[0]  #41 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_3[0]  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_0 = True  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    a = _coconut_match_set_name_a  #41 (line in Coconut source)
                    b = _coconut_match_set_name_b  #41 (line in Coconut source)

                    return CLib(mappend(a, b))  #41 (line in Coconut source)

            if not _coconut_match_check_0:  #42 (line in Coconut source)
                if _coconut_match_args_len == 2:  #42 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #42 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #42 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_4, CFLib)) and (_coconut.isinstance(_coconut_match_temp_5, CFLib)):  #42 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is CFLib and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, CFLib, 'CFLib', 1)  #42 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is CFLib and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, CFLib, 'CFLib', 1)  #42 (line in Coconut source)
                        if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #42 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_6[0]  #42 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_7[0]  #42 (line in Coconut source)
                            if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                _coconut_match_check_0 = True  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    a = _coconut_match_set_name_a  #42 (line in Coconut source)
                    b = _coconut_match_set_name_b  #42 (line in Coconut source)

                    return CFLib(mappend(a, b))  #42 (line in Coconut source)

            if not _coconut_match_check_0:  #43 (line in Coconut source)
                if _coconut_match_args_len == 2:  #43 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #43 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #43 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_8, CExe)) and (_coconut.isinstance(_coconut_match_temp_9, CExe)):  #43 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is CExe and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, CExe, 'CExe', 1)  #43 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is CExe and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, CExe, 'CExe', 1)  #43 (line in Coconut source)
                        if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #43 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_10[0]  #43 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_11[0]  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_0 = True  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    a = _coconut_match_set_name_a  #43 (line in Coconut source)
                    b = _coconut_match_set_name_b  #43 (line in Coconut source)

                    return CExe(mappend(a, b))  #43 (line in Coconut source)

            if not _coconut_match_check_0:  #44 (line in Coconut source)
                if _coconut_match_args_len == 2:  #44 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #44 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #44 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_12, CTest)) and (_coconut.isinstance(_coconut_match_temp_13, CTest)):  #44 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is CTest and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, CTest, 'CTest', 1)  #44 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is CTest and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, CTest, 'CTest', 1)  #44 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #44 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_14[0]  #44 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_15[0]  #44 (line in Coconut source)
                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    a = _coconut_match_set_name_a  #44 (line in Coconut source)
                    b = _coconut_match_set_name_b  #44 (line in Coconut source)

                    return CTest(mappend(a, b))  #44 (line in Coconut source)

            if not _coconut_match_check_0:  #45 (line in Coconut source)
                if _coconut_match_args_len == 2:  #45 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #45 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #45 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_16, CBench)) and (_coconut.isinstance(_coconut_match_temp_17, CBench)):  #45 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is CBench and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, CBench, 'CBench', 1)  #45 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is CBench and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, CBench, 'CBench', 1)  #45 (line in Coconut source)
                        if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_19 is not None):  #45 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_18[0]  #45 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_19[0]  #45 (line in Coconut source)
                            if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    a = _coconut_match_set_name_a  #45 (line in Coconut source)
                    b = _coconut_match_set_name_b  #45 (line in Coconut source)

                    return CBench(mappend(a, b))  #45 (line in Coconut source)

            if not _coconut_match_check_0:  #46 (line in Coconut source)
                if _coconut_match_args_len == 2:  #46 (line in Coconut source)
                    if not _coconut_match_kwargs:  #46 (line in Coconut source)
                        _coconut_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)

                    return _coconut_tail_call_of(error)("Cannot merge Component")  #46 (line in Coconut source)



            if _coconut_match_check_0 is False:  #39 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #25 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Component = _coconut.class_named(_coconut_py_str('Component'))(_coconut_union_Component)  #25 (line in Coconut source)
class CLib(_coconut_union_Component, _coconut.NamedTuple("CLib", [("library", 'Library')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('library',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        library: Library  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (library,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('library',))  #32 (line in Coconut source)
class CFLib(_coconut_union_Component, _coconut.NamedTuple("CFLib", [("library", 'ForeignLib')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('library',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        library: ForeignLib  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (library,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('library',))  #33 (line in Coconut source)
class CExe(_coconut_union_Component, _coconut.NamedTuple("CExe", [("executable", 'Executable')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('executable',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        executable: Executable  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (executable,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('executable',))  #34 (line in Coconut source)
class CTest(_coconut_union_Component, _coconut.NamedTuple("CTest", [("test", 'TestSuite')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('test',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        test: TestSuite  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (test,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('test',))  #35 (line in Coconut source)
class CBench(_coconut_union_Component, _coconut.NamedTuple("CBench", [("benchmark", 'Benchmark')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('benchmark',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        benchmark: Benchmark  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (benchmark,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('benchmark',))  #36 (line in Coconut source)

if TYPE_CHECKING:  #25 (line in Coconut source)
    Component: _coconut.typing.TypeAlias = CLib | CFLib | CExe | CTest | CBench  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_Component.__union_variants__ = (CLib, CFLib, CExe, CTest, CBench)  #25 (line in Coconut source)
    _coconut_union_Component.__union__ = _coconut_union_Component  #25 (line in Coconut source)
    Component = _coconut_union_Component  #25 (line in Coconut source)

if TYPE_CHECKING:  #49 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def foldComponent(library: _coconut.typing.Callable[[Library], _coconut_typevar_A_0], foreign: _coconut.typing.Callable[[ForeignLib], _coconut_typevar_A_0], executable: _coconut.typing.Callable[[Executable], _coconut_typevar_A_0], test: _coconut.typing.Callable[[TestSuite], _coconut_typevar_A_0], benchmark: _coconut.typing.Callable[[Benchmark], _coconut_typevar_A_0], component: Component) -> _coconut_typevar_A_0:  #49 (line in Coconut source)
        """
    foldComponent :: (Library -> a) -> (ForeignLib -> a) -> (Executable -> a)
        -> (TestSuite -> a) -> (Benchmark -> a) -> Component -> a
    """  #49 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #49 (line in Coconut source)
            if _coconut.isinstance(component, CLib) or _coconut.isinstance(component, CFLib) or _coconut.isinstance(component, CExe) or _coconut.isinstance(component, CTest) or _coconut.isinstance(component, CBench):  #49 (line in Coconut source)
                pass  #49 (line in Coconut source)
            else:  #49 (line in Coconut source)
                _coconut.match_must_be_total(component)  #49 (line in Coconut source)
        if _coconut.isinstance(component, CLib):  #64 (line in Coconut source)
            _coconut_case_x_0 = component.library  #64 (line in Coconut source)
            _coconut_case_f_0 = library  #64 (line in Coconut source)
            return _coconut_case_f_0(_coconut_case_x_0)  #64 (line in Coconut source)
        if _coconut.isinstance(component, CFLib):  #65 (line in Coconut source)
            _coconut_case_x_1 = component.library  #65 (line in Coconut source)
            _coconut_case_f_1 = foreign  #65 (line in Coconut source)
            return _coconut_case_f_1(_coconut_case_x_1)  #65 (line in Coconut source)
        if _coconut.isinstance(component, CExe):  #66 (line in Coconut source)
            _coconut_case_x_2 = component.executable  #66 (line in Coconut source)
            _coconut_case_f_2 = executable  #66 (line in Coconut source)
            return _coconut_case_f_2(_coconut_case_x_2)  #66 (line in Coconut source)
        if _coconut.isinstance(component, CTest):  #67 (line in Coconut source)
            _coconut_case_x_3 = component.test  #67 (line in Coconut source)
            _coconut_case_f_3 = test  #67 (line in Coconut source)
            return _coconut_case_f_3(_coconut_case_x_3)  #67 (line in Coconut source)
        if _coconut.isinstance(component, CBench):  #68 (line in Coconut source)
            _coconut_case_x_4 = component.benchmark  #68 (line in Coconut source)
            _coconut_case_f_4 = benchmark  #68 (line in Coconut source)
            return _coconut_case_f_4(_coconut_case_x_4)  #68 (line in Coconut source)


        raise _coconut.NotImplementedError  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    @_coconut_match_params('6 library, foreign, executable, test, benchmark, component', {"component": 'Component'})  #49 (line in Coconut source)
    def foldComponent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
        """
    foldComponent :: (Library -> a) -> (ForeignLib -> a) -> (Executable -> a)
        -> (TestSuite -> a) -> (Benchmark -> a) -> Component -> a
    """  #49 (line in Coconut source)


        _coconut_match_check_1 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        if not _coconut_match_check_1:  #64 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("f" not in _coconut_match_kwargs):  #64 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[0]  #64 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[5]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, CLib):  #64 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is CLib and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, CLib, 'CLib', 1)  #64 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21[0]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                f = _coconut_match_set_name_f  #64 (line in Coconut source)
                x = _coconut_match_set_name_x  #64 (line in Coconut source)

                return _coconut_tail_call_of(f)(x)  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("f" not in _coconut_match_kwargs):  #65 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[1]  #65 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[5]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, CFLib):  #65 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is CFLib and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, CFLib, 'CFLib', 1)  #65 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #65 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[0]  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                f = _coconut_match_set_name_f  #65 (line in Coconut source)
                x = _coconut_match_set_name_x  #65 (line in Coconut source)

                return _coconut_tail_call_of(f)(x)  #65 (line in Coconut source)

        if not _coconut_match_check_1:  #66 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("f" not in _coconut_match_kwargs):  #66 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[2]  #66 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[5]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, CExe):  #66 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is CExe and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, CExe, 'CExe', 1)  #66 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #66 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25[0]  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_match_check_1:  #66 (line in Coconut source)
                f = _coconut_match_set_name_f  #66 (line in Coconut source)
                x = _coconut_match_set_name_x  #66 (line in Coconut source)

                return _coconut_tail_call_of(f)(x)  #66 (line in Coconut source)

        if not _coconut_match_check_1:  #67 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("f" not in _coconut_match_kwargs):  #67 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[3]  #67 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[5]  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, CTest):  #67 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is CTest and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, CTest, 'CTest', 1)  #67 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #67 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27[0]  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_1 = True  #67 (line in Coconut source)
            if _coconut_match_check_1:  #67 (line in Coconut source)
                f = _coconut_match_set_name_f  #67 (line in Coconut source)
                x = _coconut_match_set_name_x  #67 (line in Coconut source)

                return _coconut_tail_call_of(f)(x)  #67 (line in Coconut source)

        if not _coconut_match_check_1:  #68 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("f" not in _coconut_match_kwargs):  #68 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[4]  #68 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[5]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, CBench):  #68 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is CBench and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, CBench, 'CBench', 1)  #68 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #68 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_29[0]  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_1 = True  #68 (line in Coconut source)
            if _coconut_match_check_1:  #68 (line in Coconut source)
                f = _coconut_match_set_name_f  #68 (line in Coconut source)
                x = _coconut_match_set_name_x  #68 (line in Coconut source)

                return _coconut_tail_call_of(f)(x)  #68 (line in Coconut source)



        if _coconut_match_check_1 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def foldComponent[A]', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




@_coconut_tco  #71 (line in Coconut source)
def componentBuildInfo(component: Component) -> BuildInfo:  #71 (line in Coconut source)
    """
    componentBuildInfo :: Component -> BuildInfo
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(foldComponent)(  #75 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.libBuildInfo) if TYPE_CHECKING else _coconut.operator.attrgetter("libBuildInfo")),  #76 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.foreignLibBuildInfo) if TYPE_CHECKING else _coconut.operator.attrgetter("foreignLibBuildInfo")),  #77 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.buildInfo) if TYPE_CHECKING else _coconut.operator.attrgetter("buildInfo")),  #78 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.testBuildInfo) if TYPE_CHECKING else _coconut.operator.attrgetter("testBuildInfo")),  #79 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.benchmarkBuildInfo) if TYPE_CHECKING else _coconut.operator.attrgetter("benchmarkBuildInfo")),  #80 (line in Coconut source)
        component)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(componentBuildInfo)  #71 (line in Coconut source)


def componentBuildable(component: Component) -> bool:  #85 (line in Coconut source)
    """
    componentBuildable :: Component -> Bool
    """  #88 (line in Coconut source)
    return componentBuildInfo(component).buildable  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(componentBuildable)  #85 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def componentName(component: Component) -> ComponentName:  #92 (line in Coconut source)
        """
    componentName :: Component -> ComponentName
    """  #92 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #92 (line in Coconut source)
            if _coconut.isinstance(component, CLib) or _coconut.isinstance(component, CFLib) or _coconut.isinstance(component, CExe) or _coconut.isinstance(component, CTest) or _coconut.isinstance(component, CBench):  #92 (line in Coconut source)
                pass  #92 (line in Coconut source)
            else:  #92 (line in Coconut source)
                _coconut.match_must_be_total(component)  #92 (line in Coconut source)
        if _coconut.isinstance(component, CLib):  #99 (line in Coconut source)
            _coconut_case_x_5 = component.library  #99 (line in Coconut source)
            return CLibName(_coconut_case_x_5.libName)  #99 (line in Coconut source)
        if _coconut.isinstance(component, CFLib):  #100 (line in Coconut source)
            _coconut_case_x_6 = component.library  #100 (line in Coconut source)
            return CFLibName(_coconut_case_x_6.foreignLibName)  #100 (line in Coconut source)
        if _coconut.isinstance(component, CExe):  #101 (line in Coconut source)
            _coconut_case_x_7 = component.executable  #101 (line in Coconut source)
            return CExeName(_coconut_case_x_7.exeName)  #101 (line in Coconut source)
        if _coconut.isinstance(component, CTest):  #102 (line in Coconut source)
            _coconut_case_x_8 = component.test  #102 (line in Coconut source)
            return CTestName(_coconut_case_x_8.testName)  #102 (line in Coconut source)
        if _coconut.isinstance(component, CBench):  #103 (line in Coconut source)
            _coconut_case_x_9 = component.benchmark  #103 (line in Coconut source)
            return CBenchName(_coconut_case_x_9.benchmarkName)  #103 (line in Coconut source)


        raise _coconut.NotImplementedError  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    @_coconut_match_params('1 component', {"component": 'Component', "return": 'ComponentName'})  #92 (line in Coconut source)
    def componentName(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)
        """
    componentName :: Component -> ComponentName
    """  #92 (line in Coconut source)


        _coconut_match_check_2 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        if not _coconut_match_check_2:  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, CLib):  #99 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is CLib and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, CLib, 'CLib', 1)  #99 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #99 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[0]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_2 = True  #99 (line in Coconut source)
            if _coconut_match_check_2:  #99 (line in Coconut source)
                x = _coconut_match_set_name_x  #99 (line in Coconut source)

                return _coconut_tail_call_of(CLibName)(x.libName)  #99 (line in Coconut source)

        if not _coconut_match_check_2:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, CFLib):  #100 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is CFLib and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, CFLib, 'CFLib', 1)  #100 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_2 = True  #100 (line in Coconut source)
            if _coconut_match_check_2:  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)

                return _coconut_tail_call_of(CFLibName)(x.foreignLibName)  #100 (line in Coconut source)

        if not _coconut_match_check_2:  #101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, CExe):  #101 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is CExe and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, CExe, 'CExe', 1)  #101 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #101 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35[0]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_2 = True  #101 (line in Coconut source)
            if _coconut_match_check_2:  #101 (line in Coconut source)
                x = _coconut_match_set_name_x  #101 (line in Coconut source)

                return _coconut_tail_call_of(CExeName)(x.exeName)  #101 (line in Coconut source)

        if not _coconut_match_check_2:  #102 (line in Coconut source)
            if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, CTest):  #102 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is CTest and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, CTest, 'CTest', 1)  #102 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_37[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_2 = True  #102 (line in Coconut source)
            if _coconut_match_check_2:  #102 (line in Coconut source)
                x = _coconut_match_set_name_x  #102 (line in Coconut source)

                return _coconut_tail_call_of(CTestName)(x.testName)  #102 (line in Coconut source)

        if not _coconut_match_check_2:  #103 (line in Coconut source)
            if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, CBench):  #103 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is CBench and _coconut.len(_coconut_match_temp_38) == 1 else _coconut_match_data_fields(_coconut_match_temp_38, CBench, 'CBench', 1)  #103 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_39[0]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_2 = True  #103 (line in Coconut source)
            if _coconut_match_check_2:  #103 (line in Coconut source)
                x = _coconut_match_set_name_x  #103 (line in Coconut source)

                return _coconut_tail_call_of(CBenchName)(x.benchmarkName)  #103 (line in Coconut source)



        if _coconut_match_check_2 is False:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def componentName', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




def partitionComponents(  #106 (line in Coconut source)
    components: _coconut.typing.Iterable[Component]) -> (  #107 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Sequence[Library], _coconut.typing.Sequence[ForeignLib], _coconut.typing.Sequence[Executable], _coconut.typing.Sequence[TestSuite], _coconut.typing.Sequence[Benchmark]]):  #108 (line in Coconut source)
    """
    partitionComponents :: [Component]
        -> ([Library], [ForeignLib], [Executable], [TestSuite], [Benchmark])
    """  #112 (line in Coconut source)
    _coconut_where_found_0 = list(components)  #120 (line in Coconut source)


    return T.cast(  #113 (line in Coconut source)
        T.Any,  #114 (line in Coconut source)
        tuple(  #115 (line in Coconut source)
            ([T.cast(T.Any, c)[0] for c in _coconut_where_found_0 if (isinstance)(c, kind)]  #116 (line in Coconut source)
            for kind in (CLib, CFLib, CExe, CTest, CBench))))  #117 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionComponents)  #106 (line in Coconut source)


__all__ = [  #123 (line in Coconut source)
    "CBench",  #124 (line in Coconut source)
    "CExe",  #125 (line in Coconut source)
    "CFLib",  #126 (line in Coconut source)
    "CLib",  #127 (line in Coconut source)
    "Component",  #128 (line in Coconut source)
    "componentBuildable",  #129 (line in Coconut source)
    "componentBuildInfo",  #130 (line in Coconut source)
    "componentName",  #131 (line in Coconut source)
    "CTest",  #132 (line in Coconut source)
    "foldComponent",  #133 (line in Coconut source)
    "partitionComponents"]  #134 (line in Coconut source)
