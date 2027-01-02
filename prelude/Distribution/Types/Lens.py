#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5b1cb9

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/Lens.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.Lens: lenses onto the fields of everything in a package's
description. Import it qualified; those of BuildInfo work on any component.

    from prelude.Control.Lens import over, view
    from prelude.Distribution.Types import Lens as L
    from prelude.Distribution.Types.Executable import Executable

    view(L.cppOptions, over(L.cppOptions, (. + ["-DFAST"]), Executable()))  # ["-DFAST"]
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.Control.Lens.Lens import Lens  #14 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #14 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #14 (line in Coconut source)
from prelude.Control.Lens.Traversal import Traversal  #15 (line in Coconut source)
from prelude.Control.Lens.Traversal import traversal  #15 (line in Coconut source)
from prelude.Control.Lens.Traversal import traversed  #15 (line in Coconut source)
from prelude.Control.Lens.Traversal import traverseOf  #15 (line in Coconut source)
from prelude.Control.Lens.Tuple import _2  #16 (line in Coconut source)
from prelude.Distribution.Types.Benchmark import Benchmark  #17 (line in Coconut source)
from prelude.Distribution.Types.BuildInfo import BuildInfo  #18 (line in Coconut source)
from prelude.Distribution.Types.Component import CBench  #19 (line in Coconut source)
from prelude.Distribution.Types.Component import CExe  #19 (line in Coconut source)
from prelude.Distribution.Types.Component import CFLib  #19 (line in Coconut source)
from prelude.Distribution.Types.Component import CLib  #19 (line in Coconut source)
from prelude.Distribution.Types.Component import CTest  #19 (line in Coconut source)
from prelude.Distribution.Types.Component import componentBuildInfo  #19 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import Arch_  #27 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import Impl  #27 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import OS_  #27 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import PackageFlag_  #27 (line in Coconut source)
from prelude.Distribution.Types.Executable import Executable  #28 (line in Coconut source)
from prelude.Distribution.Types.ForeignLib import ForeignLib  #29 (line in Coconut source)
from prelude.Distribution.Types.Library import Library  #30 (line in Coconut source)
from prelude.Distribution.Types.PackageDescription import PackageDescription  #31 (line in Coconut source)
from prelude.Distribution.Types.TestSuite import TestSuite  #32 (line in Coconut source)
from prelude.base.classes import pure  #33 (line in Coconut source)
from prelude.base.foldable import traverse  #34 (line in Coconut source)

#: where each kind of component has its BuildInfo
_INFO: T.Dict[T.Any, str] = {  #37 (line in Coconut source)
    Library: "libBuildInfo",  #38 (line in Coconut source)
    ForeignLib: "foreignLibBuildInfo",  #39 (line in Coconut source)
    Executable: "buildInfo",  #40 (line in Coconut source)
    TestSuite: "testBuildInfo",  #41 (line in Coconut source)
    Benchmark: "benchmarkBuildInfo"}  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _info_field(x: T.Any) -> T.Any:  #46 (line in Coconut source)
    # other types say it themselves
    if (__coconut_none_coalesce_0__ := _INFO.get(type(x))) is None:  #48 (line in Coconut source)
        return _coconut_tail_call_of(getattr)(type(x), "__infoField__", None)  #48 (line in Coconut source)
    return __coconut_none_coalesce_0__  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_info_field)  #46 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def _get_info(x: T.Any) -> BuildInfo:  #51 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(BuildInfo, _coconut.typing.cast(BuildInfo, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #53 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #53 (line in Coconut source)
            _coconut_case_x_0 = x  #53 (line in Coconut source)
            return _coconut_case_x_0  #53 (line in Coconut source)
        _coconut_case_x_1 = x  #54 (line in Coconut source)
        if _info_field(_coconut_case_x_1) is not None:  #54 (line in Coconut source)
            return getattr(_coconut_case_x_1, _info_field(_coconut_case_x_1))  #54 (line in Coconut source)
        component = _coconut_sentinel  #55 (line in Coconut source)
        return componentBuildInfo(component)  #55 (line in Coconut source)


else:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'BuildInfo'})  #51 (line in Coconut source)
    def _get_info(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #53 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, BuildInfo):  #53 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                x = _coconut_match_set_name_x  #53 (line in Coconut source)

                return x  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #54 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                x = _coconut_match_set_name_x  #54 (line in Coconut source)
                if _info_field(x) is not None:  #54 (line in Coconut source)

                    return _coconut_tail_call_of(getattr)(x, _info_field(x))  #54 (line in Coconut source)
                else:  #54 (line in Coconut source)
                    _coconut_match_check_0 = False  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("component" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("component")  #55 (line in Coconut source)
                _coconut_match_set_name_component = _coconut_match_temp_2  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                component = _coconut_match_set_name_component  #55 (line in Coconut source)

                return _coconut_tail_call_of(componentBuildInfo)(component)  #55 (line in Coconut source)



        if _coconut_match_check_0 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_info', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




if TYPE_CHECKING:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    def _set_info(x: T.Any, info: BuildInfo) -> T.Any:  #58 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(BuildInfo, _coconut.typing.cast(BuildInfo, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #60 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #60 (line in Coconut source)
            return info  #60 (line in Coconut source)
        _coconut_case_item_0 = x  #61 (line in Coconut source)
        if _coconut.bool():  #62 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #61 (line in Coconut source)
            return (type(_coconut_case_x_2)(_set_info(tuple(_coconut_case_x_2)[0], info)))  #62 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #64 (line in Coconut source)
        return _coconut_case_x_3._replace(**{_info_field(_coconut_case_x_3): info})  #64 (line in Coconut source)


#: class HasBuildInfo a where buildInfo :: Lens' a BuildInfo
else:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    @_coconut_match_params('0 x, info', {"x": 'T.Any', "info": 'BuildInfo', "return": 'T.Any'})  #58 (line in Coconut source)
    def _set_info(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #58 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #58 (line in Coconut source)
        if not _coconut_match_check_1:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("info" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], BuildInfo):  #60 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("info")  #60 (line in Coconut source)
                    _coconut_match_set_name_info = _coconut_match_temp_3  #60 (line in Coconut source)
                    if not _coconut_match_kwargs:  #60 (line in Coconut source)
                        _coconut_match_check_1 = True  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                info = _coconut_match_set_name_info  #60 (line in Coconut source)

                return info  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("info" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #61 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("info")  #61 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, (CLib, CFLib, CExe, CTest, CBench)):  #61 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #61 (line in Coconut source)
                    _coconut_match_set_name_info = _coconut_match_temp_5  #61 (line in Coconut source)
                    if not _coconut_match_kwargs:  #61 (line in Coconut source)
                        _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)
                x = _coconut_match_set_name_x  #61 (line in Coconut source)
                info = _coconut_match_set_name_info  #61 (line in Coconut source)

                return _coconut_tail_call_of(type(x))(_set_info(tuple(x)[0], info))  #62 (line in Coconut source)

        if not _coconut_match_check_1:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("info" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #64 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("info")  #64 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #64 (line in Coconut source)
                _coconut_match_set_name_info = _coconut_match_temp_7  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                x = _coconut_match_set_name_x  #64 (line in Coconut source)
                info = _coconut_match_set_name_info  #64 (line in Coconut source)

                return _coconut_tail_call_of(x._replace)(**{_info_field(x): info})  #64 (line in Coconut source)




        if _coconut_match_check_1 is False:  #58 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _set_info', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)




buildInfo: Lens = lens(_get_info, _set_info)  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _each(parts: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Traversal])]) -> Traversal:  #71 (line in Coconut source)
    # everything that the optics find in each of the fields
    def _coconut_lambda_builder_0(_coconut_lambda_refs_0):  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            func = x = _coconut.typing.cast(_coconut.typing.Any, None)  #73 (line in Coconut source)
        else:  #73 (line in Coconut source)
            try: func = _coconut_lambda_refs_0()[0]()  #73 (line in Coconut source)
            except _coconut.NameError: pass  #73 (line in Coconut source)
            try: x = _coconut_lambda_refs_0()[1]()  #73 (line in Coconut source)
            except _coconut.NameError: pass  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(traverseOf(optic, func, getattr(x, name))) for [name, optic] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #75 (line in Coconut source)
        else:  #73 (line in Coconut source)
            @_coconut_tco  #73 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #73 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
                if TYPE_CHECKING:  #73 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut.unmatched  #73 (line in Coconut source)
                    _coconut_match_set_name_optic = _coconut.unmatched  #73 (line in Coconut source)
                    name = _coconut.unmatched  #75 (line in Coconut source)
                    optic = _coconut.unmatched  #75 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #73 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((name, optic))', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #73 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #73 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((name, optic))', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_8[0]  #73 (line in Coconut source)
                _coconut_match_set_name_optic = _coconut_match_temp_8[1]  #73 (line in Coconut source)
                if _coconut_match_kwargs:  #73 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((name, optic))', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)
                name = _coconut_match_set_name_name  #73 (line in Coconut source)
                optic = _coconut_match_set_name_optic  #73 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #73 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((name, optic))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #73 (line in Coconut source)
                return _coconut_tail_call_of(traverseOf)(optic, func, getattr(x, name))  #75 (line in Coconut source)

        return _coconut_lambda_0  #73 (line in Coconut source)
    return _coconut_tail_call_of(traversal)(  #73 (line in Coconut source)
        lambda func, x:  #74 (line in Coconut source)
        (fmap)(lambda new: x._replace(**{name: y for (name, _optic), y in zip(parts, new)}),  #77 (line in Coconut source)
        traverse(  #74 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(traverseOf(optic, func, getattr(x, name))) for [name, optic] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(TYPE_CHECKING or (lambda: (lambda: func, lambda: x, ))))), parts)))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #71 (line in Coconut source)


_IN_DESCRIPTION: Traversal = _each([  #81 (line in Coconut source)
        (name, _coconut_forward_compose(buildInfo, traversed))  #83 (line in Coconut source)
        for name in [  #84 (line in Coconut source)
            "library",  #85 (line in Coconut source)
            "subLibraries",  #86 (line in Coconut source)
            "executables",  #87 (line in Coconut source)
            "foreignLibs",  #88 (line in Coconut source)
            "testSuites",  #89 (line in Coconut source)
            "benchmarks"]])  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)


def _in_trees(optic: Traversal) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Traversal])]:  #96 (line in Coconut source)
    return [  #97 (line in Coconut source)
        ("condLibrary", _coconut_forward_compose(optic, traversed)), *(  #98 (line in Coconut source)
            (name, _coconut_forward_compose(optic, _2, traversed))  #100 (line in Coconut source)
            for name in [  #101 (line in Coconut source)
                "condSubLibraries",  #102 (line in Coconut source)
                "condForeignLibs",  #103 (line in Coconut source)
                "condExecutables",  #104 (line in Coconut source)
                "condTestSuites",  #105 (line in Coconut source)
                "condBenchmarks"])]  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_trees)  #96 (line in Coconut source)


_IN_GENERIC: Traversal = _each(  #112 (line in Coconut source)
    [("packageDescription", _IN_DESCRIPTION), *_in_trees(_coconut_forward_compose(buildInfo, traversed))])  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)

#: class HasBuildInfos a where traverseBuildInfos :: Traversal' a BuildInfo
#: -- of a description, with conditions or without
traverseBuildInfos: Traversal = traversal(  #118 (line in Coconut source)
    lambda func, x: traverseOf(  #119 (line in Coconut source)
        _IN_DESCRIPTION if (isinstance)(x, PackageDescription) else _IN_GENERIC, func, x))  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)

#: allCondTrees :: Traversal' GenericPackageDescription (CondTree ConfVar a)
allCondTrees: Traversal = _each(_in_trees(lambda x: x))  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _variant(constructor: T.Any, value: _coconut.typing.Callable[[T.Any], T.Any]) -> Traversal:  #128 (line in Coconut source)
    return _coconut_tail_call_of(traversal)(  #129 (line in Coconut source)
        lambda func, x: (fmap)(constructor, func(value(x))) if  #130 (line in Coconut source)
        (isinstance)(x, constructor)  #131 (line in Coconut source)
        else pure(x))  #132 (line in Coconut source)


#: _OS :: Traversal' ConfVar OS
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variant)  #128 (line in Coconut source)


_OS: Traversal = _variant(OS_, ((lambda _coconut_obj: _coconut_obj.system) if TYPE_CHECKING else _coconut.operator.attrgetter("system")))  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)

#: _Arch :: Traversal' ConfVar Arch
_Arch: Traversal = _variant(Arch_, ((lambda _coconut_obj: _coconut_obj.arch) if TYPE_CHECKING else _coconut.operator.attrgetter("arch")))  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)

#: _PackageFlag :: Traversal' ConfVar FlagName
_PackageFlag: Traversal = _variant(PackageFlag_, ((lambda _coconut_obj: _coconut_obj.flag) if TYPE_CHECKING else _coconut.operator.attrgetter("flag")))  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)

#: _Impl :: Traversal' ConfVar (CompilerFlavor, VersionRange)
_Impl: Traversal = traversal(  #146 (line in Coconut source)
    lambda func, x: (fmap)(lambda new: Impl(*new), func(tuple(x))) if  #147 (line in Coconut source)
    (isinstance)(x, Impl)  #148 (line in Coconut source)
    else pure(x))  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)

#: allLibraries :: Traversal' PackageDescription Library
allLibraries: Traversal = _each([("library", traversed), ("subLibraries", traversed)])  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)

# the fields of a BuildInfo:
buildable: Lens = _coconut_forward_compose(field("buildable"), buildInfo)  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)
buildTools: Lens = _coconut_forward_compose(field("buildTools"), buildInfo)  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)
buildToolDepends: Lens = _coconut_forward_compose(field("buildToolDepends"), buildInfo)  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)
cppOptions: Lens = _coconut_forward_compose(field("cppOptions"), buildInfo)  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)
asmOptions: Lens = _coconut_forward_compose(field("asmOptions"), buildInfo)  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)
cmmOptions: Lens = _coconut_forward_compose(field("cmmOptions"), buildInfo)  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)
ccOptions: Lens = _coconut_forward_compose(field("ccOptions"), buildInfo)  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)
cxxOptions: Lens = _coconut_forward_compose(field("cxxOptions"), buildInfo)  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)
jsppOptions: Lens = _coconut_forward_compose(field("jsppOptions"), buildInfo)  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #164 (line in Coconut source)
ldOptions: Lens = _coconut_forward_compose(field("ldOptions"), buildInfo)  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)
hsc2hsOptions: Lens = _coconut_forward_compose(field("hsc2hsOptions"), buildInfo)  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)
pkgconfigDepends: Lens = _coconut_forward_compose(field("pkgconfigDepends"), buildInfo)  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)
frameworks: Lens = _coconut_forward_compose(field("frameworks"), buildInfo)  #168 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)
extraFrameworkDirs: Lens = _coconut_forward_compose(field("extraFrameworkDirs"), buildInfo)  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)
asmSources: Lens = _coconut_forward_compose(field("asmSources"), buildInfo)  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)
cmmSources: Lens = _coconut_forward_compose(field("cmmSources"), buildInfo)  #171 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #171 (line in Coconut source)
cSources: Lens = _coconut_forward_compose(field("cSources"), buildInfo)  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)
cxxSources: Lens = _coconut_forward_compose(field("cxxSources"), buildInfo)  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #173 (line in Coconut source)
jsSources: Lens = _coconut_forward_compose(field("jsSources"), buildInfo)  #174 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #174 (line in Coconut source)
hsSourceDirs: Lens = _coconut_forward_compose(field("hsSourceDirs"), buildInfo)  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)
otherModules: Lens = _coconut_forward_compose(field("otherModules"), buildInfo)  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)
virtualModules: Lens = _coconut_forward_compose(field("virtualModules"), buildInfo)  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)
autogenModules: Lens = _coconut_forward_compose(field("autogenModules"), buildInfo)  #178 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #178 (line in Coconut source)
defaultLanguage: Lens = _coconut_forward_compose(field("defaultLanguage"), buildInfo)  #179 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #179 (line in Coconut source)
otherLanguages: Lens = _coconut_forward_compose(field("otherLanguages"), buildInfo)  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)
defaultExtensions: Lens = _coconut_forward_compose(field("defaultExtensions"), buildInfo)  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #181 (line in Coconut source)
otherExtensions: Lens = _coconut_forward_compose(field("otherExtensions"), buildInfo)  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)
oldExtensions: Lens = _coconut_forward_compose(field("oldExtensions"), buildInfo)  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)
extraLibs: Lens = _coconut_forward_compose(field("extraLibs"), buildInfo)  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)
extraLibsStatic: Lens = _coconut_forward_compose(field("extraLibsStatic"), buildInfo)  #185 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #185 (line in Coconut source)
extraGHCiLibs: Lens = _coconut_forward_compose(field("extraGHCiLibs"), buildInfo)  #186 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #186 (line in Coconut source)
extraBundledLibs: Lens = _coconut_forward_compose(field("extraBundledLibs"), buildInfo)  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)
extraLibFlavours: Lens = _coconut_forward_compose(field("extraLibFlavours"), buildInfo)  #188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #188 (line in Coconut source)
extraDynLibFlavours: Lens = _coconut_forward_compose(field("extraDynLibFlavours"), buildInfo)  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)
extraLibDirs: Lens = _coconut_forward_compose(field("extraLibDirs"), buildInfo)  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)
extraLibDirsStatic: Lens = _coconut_forward_compose(field("extraLibDirsStatic"), buildInfo)  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)
includeDirs: Lens = _coconut_forward_compose(field("includeDirs"), buildInfo)  #192 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)
includes: Lens = _coconut_forward_compose(field("includes"), buildInfo)  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)
autogenIncludes: Lens = _coconut_forward_compose(field("autogenIncludes"), buildInfo)  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)
installIncludes: Lens = _coconut_forward_compose(field("installIncludes"), buildInfo)  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)
options: Lens = _coconut_forward_compose(field("options"), buildInfo)  #196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #196 (line in Coconut source)
profOptions: Lens = _coconut_forward_compose(field("profOptions"), buildInfo)  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)
sharedOptions: Lens = _coconut_forward_compose(field("sharedOptions"), buildInfo)  #198 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #198 (line in Coconut source)
profSharedOptions: Lens = _coconut_forward_compose(field("profSharedOptions"), buildInfo)  #199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #199 (line in Coconut source)
staticOptions: Lens = _coconut_forward_compose(field("staticOptions"), buildInfo)  #200 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #200 (line in Coconut source)
customFieldsBI: Lens = _coconut_forward_compose(field("customFieldsBI"), buildInfo)  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)
targetBuildDepends: Lens = _coconut_forward_compose(field("targetBuildDepends"), buildInfo)  #202 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #202 (line in Coconut source)
mixins: Lens = _coconut_forward_compose(field("mixins"), buildInfo)  #203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #203 (line in Coconut source)

# of a package's description:
specVersion: Lens = field("specVersion")  #206 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #206 (line in Coconut source)
package: Lens = field("package")  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)
licenseRaw: Lens = field("licenseRaw")  #208 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #208 (line in Coconut source)
licenseFiles: Lens = field("licenseFiles")  #209 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)
copyright: Lens = field("copyright")  #210 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #210 (line in Coconut source)
maintainer: Lens = field("maintainer")  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #211 (line in Coconut source)
author: Lens = field("author")  #212 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #212 (line in Coconut source)
stability: Lens = field("stability")  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)
testedWith: Lens = field("testedWith")  #214 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #214 (line in Coconut source)
homepage: Lens = field("homepage")  #215 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #215 (line in Coconut source)
pkgUrl: Lens = field("pkgUrl")  #216 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #216 (line in Coconut source)
bugReports: Lens = field("bugReports")  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #217 (line in Coconut source)
sourceRepos: Lens = field("sourceRepos")  #218 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #218 (line in Coconut source)
synopsis: Lens = field("synopsis")  #219 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #219 (line in Coconut source)
description: Lens = field("description")  #220 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #220 (line in Coconut source)
category: Lens = field("category")  #221 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #221 (line in Coconut source)
customFieldsPD: Lens = field("customFieldsPD")  #222 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #222 (line in Coconut source)
buildTypeRaw: Lens = field("buildTypeRaw")  #223 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #223 (line in Coconut source)
setupBuildInfo: Lens = field("setupBuildInfo")  #224 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #224 (line in Coconut source)
library: Lens = field("library")  #225 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #225 (line in Coconut source)
subLibraries: Lens = field("subLibraries")  #226 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #226 (line in Coconut source)
executables: Lens = field("executables")  #227 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #227 (line in Coconut source)
foreignLibs: Lens = field("foreignLibs")  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)
testSuites: Lens = field("testSuites")  #229 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #229 (line in Coconut source)
benchmarks: Lens = field("benchmarks")  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #230 (line in Coconut source)
dataFiles: Lens = field("dataFiles")  #231 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #231 (line in Coconut source)
dataDir: Lens = field("dataDir")  #232 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)
extraSrcFiles: Lens = field("extraSrcFiles")  #233 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #233 (line in Coconut source)
extraTmpFiles: Lens = field("extraTmpFiles")  #234 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #234 (line in Coconut source)
extraDocFiles: Lens = field("extraDocFiles")  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #235 (line in Coconut source)
extraFiles: Lens = field("extraFiles")  #236 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #236 (line in Coconut source)

# of a description with its conditions:
packageDescription: Lens = field("packageDescription")  #239 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #239 (line in Coconut source)
gpdScannedVersion: Lens = field("gpdScannedVersion")  #240 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #240 (line in Coconut source)
genPackageFlags: Lens = field("genPackageFlags")  #241 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)
condLibrary: Lens = field("condLibrary")  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)
condSubLibraries: Lens = field("condSubLibraries")  #243 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #243 (line in Coconut source)
condForeignLibs: Lens = field("condForeignLibs")  #244 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #244 (line in Coconut source)
condExecutables: Lens = field("condExecutables")  #245 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #245 (line in Coconut source)
condTestSuites: Lens = field("condTestSuites")  #246 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #246 (line in Coconut source)
condBenchmarks: Lens = field("condBenchmarks")  #247 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #247 (line in Coconut source)

# of a flag:
flagName: Lens = field("flagName")  #250 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #250 (line in Coconut source)
flagDescription: Lens = field("flagDescription")  #251 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #251 (line in Coconut source)
flagDefault: Lens = field("flagDefault")  #252 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #252 (line in Coconut source)
flagManual: Lens = field("flagManual")  #253 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #253 (line in Coconut source)

# of a package with its version:
pkgName: Lens = field("pkgName")  #256 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)
pkgVersion: Lens = field("pkgVersion")  #257 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #257 (line in Coconut source)

# of a library:
libName: Lens = field("libName")  #260 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #260 (line in Coconut source)
exposedModules: Lens = field("exposedModules")  #261 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #261 (line in Coconut source)
reexportedModules: Lens = field("reexportedModules")  #262 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #262 (line in Coconut source)
signatures: Lens = field("signatures")  #263 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #263 (line in Coconut source)
libExposed: Lens = field("libExposed")  #264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)
libVisibility: Lens = field("libVisibility")  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)
libBuildInfo: Lens = field("libBuildInfo")  #266 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #266 (line in Coconut source)

# of an executable:
exeName: Lens = field("exeName")  #269 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #269 (line in Coconut source)
modulePath: Lens = field("modulePath")  #270 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #270 (line in Coconut source)
exeScope: Lens = field("exeScope")  #271 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #271 (line in Coconut source)

# of a foreign library:
foreignLibName: Lens = field("foreignLibName")  #274 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #274 (line in Coconut source)
foreignLibType: Lens = field("foreignLibType")  #275 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #275 (line in Coconut source)
foreignLibOptions: Lens = field("foreignLibOptions")  #276 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #276 (line in Coconut source)
foreignLibBuildInfo: Lens = field("foreignLibBuildInfo")  #277 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #277 (line in Coconut source)
foreignLibVersionInfo: Lens = field("foreignLibVersionInfo")  #278 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #278 (line in Coconut source)
foreignLibVersionLinux: Lens = field("foreignLibVersionLinux")  #279 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #279 (line in Coconut source)
foreignLibModDefFile: Lens = field("foreignLibModDefFile")  #280 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #280 (line in Coconut source)

# of a test suite:
testName: Lens = field("testName")  #283 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #283 (line in Coconut source)
testInterface: Lens = field("testInterface")  #284 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #284 (line in Coconut source)
testBuildInfo: Lens = field("testBuildInfo")  #285 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #285 (line in Coconut source)
testCodeGenerators: Lens = field("testCodeGenerators")  #286 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #286 (line in Coconut source)

# of a benchmark:
benchmarkName: Lens = field("benchmarkName")  #289 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #289 (line in Coconut source)
benchmarkInterface: Lens = field("benchmarkInterface")  #290 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #290 (line in Coconut source)
benchmarkBuildInfo: Lens = field("benchmarkBuildInfo")  #291 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #291 (line in Coconut source)

# of a repository:
repoKind: Lens = field("repoKind")  #294 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #294 (line in Coconut source)
repoType: Lens = field("repoType")  #295 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #295 (line in Coconut source)
repoLocation: Lens = field("repoLocation")  #296 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #296 (line in Coconut source)
repoModule: Lens = field("repoModule")  #297 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #297 (line in Coconut source)
repoBranch: Lens = field("repoBranch")  #298 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #298 (line in Coconut source)
repoTag: Lens = field("repoTag")  #299 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #299 (line in Coconut source)
repoSubdir: Lens = field("repoSubdir")  #300 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #300 (line in Coconut source)

# of what a Setup.hs needs:
setupDepends: Lens = field("setupDepends")  #303 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #303 (line in Coconut source)
defaultSetupDepends: Lens = field("defaultSetupDepends")  #304 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #304 (line in Coconut source)


__all__ = [  #307 (line in Coconut source)
    "_OS",  #308 (line in Coconut source)
    "_Arch",  #309 (line in Coconut source)
    "_PackageFlag",  #310 (line in Coconut source)
    "_Impl",  #311 (line in Coconut source)
    "allCondTrees",  #312 (line in Coconut source)
    "allLibraries",  #313 (line in Coconut source)
    "asmOptions",  #314 (line in Coconut source)
    "asmSources",  #315 (line in Coconut source)
    "author",  #316 (line in Coconut source)
    "autogenIncludes",  #317 (line in Coconut source)
    "autogenModules",  #318 (line in Coconut source)
    "benchmarkBuildInfo",  #319 (line in Coconut source)
    "benchmarkInterface",  #320 (line in Coconut source)
    "benchmarkName",  #321 (line in Coconut source)
    "benchmarks",  #322 (line in Coconut source)
    "bugReports",  #323 (line in Coconut source)
    "buildable",  #324 (line in Coconut source)
    "buildInfo",  #325 (line in Coconut source)
    "buildToolDepends",  #326 (line in Coconut source)
    "buildTools",  #327 (line in Coconut source)
    "buildTypeRaw",  #328 (line in Coconut source)
    "category",  #329 (line in Coconut source)
    "ccOptions",  #330 (line in Coconut source)
    "cmmOptions",  #331 (line in Coconut source)
    "cmmSources",  #332 (line in Coconut source)
    "condBenchmarks",  #333 (line in Coconut source)
    "condExecutables",  #334 (line in Coconut source)
    "condForeignLibs",  #335 (line in Coconut source)
    "condLibrary",  #336 (line in Coconut source)
    "condSubLibraries",  #337 (line in Coconut source)
    "condTestSuites",  #338 (line in Coconut source)
    "copyright",  #339 (line in Coconut source)
    "cppOptions",  #340 (line in Coconut source)
    "cSources",  #341 (line in Coconut source)
    "customFieldsBI",  #342 (line in Coconut source)
    "customFieldsPD",  #343 (line in Coconut source)
    "cxxOptions",  #344 (line in Coconut source)
    "cxxSources",  #345 (line in Coconut source)
    "dataDir",  #346 (line in Coconut source)
    "dataFiles",  #347 (line in Coconut source)
    "defaultExtensions",  #348 (line in Coconut source)
    "defaultLanguage",  #349 (line in Coconut source)
    "defaultSetupDepends",  #350 (line in Coconut source)
    "description",  #351 (line in Coconut source)
    "executables",  #352 (line in Coconut source)
    "exeName",  #353 (line in Coconut source)
    "exeScope",  #354 (line in Coconut source)
    "exposedModules",  #355 (line in Coconut source)
    "extraBundledLibs",  #356 (line in Coconut source)
    "extraDocFiles",  #357 (line in Coconut source)
    "extraDynLibFlavours",  #358 (line in Coconut source)
    "extraFiles",  #359 (line in Coconut source)
    "extraFrameworkDirs",  #360 (line in Coconut source)
    "extraGHCiLibs",  #361 (line in Coconut source)
    "extraLibDirs",  #362 (line in Coconut source)
    "extraLibDirsStatic",  #363 (line in Coconut source)
    "extraLibFlavours",  #364 (line in Coconut source)
    "extraLibs",  #365 (line in Coconut source)
    "extraLibsStatic",  #366 (line in Coconut source)
    "extraSrcFiles",  #367 (line in Coconut source)
    "extraTmpFiles",  #368 (line in Coconut source)
    "flagDefault",  #369 (line in Coconut source)
    "flagDescription",  #370 (line in Coconut source)
    "flagManual",  #371 (line in Coconut source)
    "flagName",  #372 (line in Coconut source)
    "foreignLibBuildInfo",  #373 (line in Coconut source)
    "foreignLibModDefFile",  #374 (line in Coconut source)
    "foreignLibName",  #375 (line in Coconut source)
    "foreignLibOptions",  #376 (line in Coconut source)
    "foreignLibs",  #377 (line in Coconut source)
    "foreignLibType",  #378 (line in Coconut source)
    "foreignLibVersionInfo",  #379 (line in Coconut source)
    "foreignLibVersionLinux",  #380 (line in Coconut source)
    "frameworks",  #381 (line in Coconut source)
    "genPackageFlags",  #382 (line in Coconut source)
    "gpdScannedVersion",  #383 (line in Coconut source)
    "homepage",  #384 (line in Coconut source)
    "hsc2hsOptions",  #385 (line in Coconut source)
    "hsSourceDirs",  #386 (line in Coconut source)
    "includeDirs",  #387 (line in Coconut source)
    "includes",  #388 (line in Coconut source)
    "installIncludes",  #389 (line in Coconut source)
    "jsppOptions",  #390 (line in Coconut source)
    "jsSources",  #391 (line in Coconut source)
    "ldOptions",  #392 (line in Coconut source)
    "libBuildInfo",  #393 (line in Coconut source)
    "libExposed",  #394 (line in Coconut source)
    "libName",  #395 (line in Coconut source)
    "library",  #396 (line in Coconut source)
    "libVisibility",  #397 (line in Coconut source)
    "licenseFiles",  #398 (line in Coconut source)
    "licenseRaw",  #399 (line in Coconut source)
    "maintainer",  #400 (line in Coconut source)
    "mixins",  #401 (line in Coconut source)
    "modulePath",  #402 (line in Coconut source)
    "oldExtensions",  #403 (line in Coconut source)
    "options",  #404 (line in Coconut source)
    "otherExtensions",  #405 (line in Coconut source)
    "otherLanguages",  #406 (line in Coconut source)
    "otherModules",  #407 (line in Coconut source)
    "package",  #408 (line in Coconut source)
    "packageDescription",  #409 (line in Coconut source)
    "pkgconfigDepends",  #410 (line in Coconut source)
    "pkgName",  #411 (line in Coconut source)
    "pkgUrl",  #412 (line in Coconut source)
    "pkgVersion",  #413 (line in Coconut source)
    "profOptions",  #414 (line in Coconut source)
    "profSharedOptions",  #415 (line in Coconut source)
    "reexportedModules",  #416 (line in Coconut source)
    "repoBranch",  #417 (line in Coconut source)
    "repoKind",  #418 (line in Coconut source)
    "repoLocation",  #419 (line in Coconut source)
    "repoModule",  #420 (line in Coconut source)
    "repoSubdir",  #421 (line in Coconut source)
    "repoTag",  #422 (line in Coconut source)
    "repoType",  #423 (line in Coconut source)
    "setupBuildInfo",  #424 (line in Coconut source)
    "setupDepends",  #425 (line in Coconut source)
    "sharedOptions",  #426 (line in Coconut source)
    "signatures",  #427 (line in Coconut source)
    "sourceRepos",  #428 (line in Coconut source)
    "specVersion",  #429 (line in Coconut source)
    "stability",  #430 (line in Coconut source)
    "staticOptions",  #431 (line in Coconut source)
    "subLibraries",  #432 (line in Coconut source)
    "synopsis",  #433 (line in Coconut source)
    "targetBuildDepends",  #434 (line in Coconut source)
    "testBuildInfo",  #435 (line in Coconut source)
    "testCodeGenerators",  #436 (line in Coconut source)
    "testedWith",  #437 (line in Coconut source)
    "testInterface",  #438 (line in Coconut source)
    "testName",  #439 (line in Coconut source)
    "testSuites",  #440 (line in Coconut source)
    "traverseBuildInfos",  #441 (line in Coconut source)
    "virtualModules"]  #442 (line in Coconut source)
