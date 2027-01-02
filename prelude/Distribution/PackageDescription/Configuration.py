#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdbf860c9

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/PackageDescription/Configuration.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.PackageDescription.Configuration: what a package is like on a
system, with a compiler and flags, which its conditions depend on.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Control.Lens import over  #8 (line in Coconut source)
from prelude.Control.Lens import set_  #8 (line in Coconut source)
from prelude.Control.Lens import view  #8 (line in Coconut source)
from prelude.Distribution.Compiler import CompilerFlavor  #9 (line in Coconut source)
from prelude.Distribution.Compiler import CompilerInfo  #9 (line in Coconut source)
from prelude.Distribution.PackageDescription.Utils import cabalBug  #10 (line in Coconut source)
from prelude.Distribution.PackageDescription.Utils import userBug  #10 (line in Coconut source)
from prelude.Distribution.Parsec import ParsecParser  #11 (line in Coconut source)
from prelude.Distribution.Parsec import munch1  #11 (line in Coconut source)
from prelude.Distribution.Parsec import parsec  #11 (line in Coconut source)
from prelude.Distribution.Pretty import prettyShow  #12 (line in Coconut source)
from prelude.Distribution.System import Arch  #13 (line in Coconut source)
from prelude.Distribution.System import OS  #13 (line in Coconut source)
from prelude.Distribution.System import Platform  #13 (line in Coconut source)
from prelude.Distribution.Types.BuildInfo import BuildInfo  #14 (line in Coconut source)
from prelude.Distribution.Types.Component import CBench  #15 (line in Coconut source)
from prelude.Distribution.Types.Component import CExe  #15 (line in Coconut source)
from prelude.Distribution.Types.Component import CFLib  #15 (line in Coconut source)
from prelude.Distribution.Types.Component import CLib  #15 (line in Coconut source)
from prelude.Distribution.Types.Component import CTest  #15 (line in Coconut source)
from prelude.Distribution.Types.Component import Component  #15 (line in Coconut source)
from prelude.Distribution.Types.Component import componentName  #15 (line in Coconut source)
from prelude.Distribution.Types.ComponentRequestedSpec import AnyComponentRequestedSpec  #24 (line in Coconut source)
from prelude.Distribution.Types.ComponentRequestedSpec import componentNameRequested  #24 (line in Coconut source)
from prelude.Distribution.Types.CondTree import CondTree  #28 (line in Coconut source)
from prelude.Distribution.Types.CondTree import condIfThen  #28 (line in Coconut source)
from prelude.Distribution.Types.CondTree import condIfThenElse  #28 (line in Coconut source)
from prelude.Distribution.Types.CondTree import extractCondition  #28 (line in Coconut source)
from prelude.Distribution.Types.CondTree import ignoreConditions  #28 (line in Coconut source)
from prelude.Distribution.Types.CondTree import mapCondTree  #28 (line in Coconut source)
from prelude.Distribution.Types.CondTree import mapTreeData  #28 (line in Coconut source)
from prelude.Distribution.Types.CondTree import simplifyCondTree  #28 (line in Coconut source)
from prelude.Distribution.Types.Condition import CAnd  #38 (line in Coconut source)
from prelude.Distribution.Types.Condition import CNot  #38 (line in Coconut source)
from prelude.Distribution.Types.Condition import COr  #38 (line in Coconut source)
from prelude.Distribution.Types.Condition import Condition  #38 (line in Coconut source)
from prelude.Distribution.Types.Condition import Lit  #38 (line in Coconut source)
from prelude.Distribution.Types.Condition import Var  #38 (line in Coconut source)
from prelude.Distribution.Types.Condition import simplifyCondition  #38 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import Arch_  #47 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import ConfVar  #47 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import Impl  #47 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import OS_  #47 (line in Coconut source)
from prelude.Distribution.Types.ConfVar import PackageFlag_  #47 (line in Coconut source)
from prelude.Distribution.Types.Dependency import Dependency  #48 (line in Coconut source)
from prelude.Distribution.Types.DependencyMap import DependencyMap  #49 (line in Coconut source)
from prelude.Distribution.Types.DependencyMap import constrainBy  #49 (line in Coconut source)
from prelude.Distribution.Types.DependencyMap import fromDepMap  #49 (line in Coconut source)
from prelude.Distribution.Types.DependencyMap import toDepMap  #49 (line in Coconut source)
from prelude.Distribution.Types.DependencySatisfaction import DependencySatisfaction  #55 (line in Coconut source)
from prelude.Distribution.Types.DependencySatisfaction import Unsatisfied  #55 (line in Coconut source)
from prelude.Distribution.Types.Flag import FlagAssignment  #59 (line in Coconut source)
from prelude.Distribution.Types.Flag import FlagName  #59 (line in Coconut source)
from prelude.Distribution.Types.Flag import PackageFlag  #59 (line in Coconut source)
from prelude.Distribution.Types.Flag import insertFlagAssignment  #59 (line in Coconut source)
from prelude.Distribution.Types.Flag import lookupFlagAssignment  #59 (line in Coconut source)
from prelude.Distribution.Types.Flag import mkFlagAssignment  #59 (line in Coconut source)
from prelude.Distribution.Types.GenericPackageDescription import GenericPackageDescription  #67 (line in Coconut source)
from prelude.Distribution.Types.Lens import buildInfo  #70 (line in Coconut source)
from prelude.Distribution.Types.Lens import targetBuildDepends  #70 (line in Coconut source)
from prelude.Distribution.Types.Lens import traverseBuildInfos  #70 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LMainLibName  #75 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LSubLibName  #75 (line in Coconut source)
from prelude.Distribution.Types.MissingDependency import MissingDependency  #76 (line in Coconut source)
from prelude.Distribution.Types.PackageDescription import PackageDescription  #77 (line in Coconut source)
from prelude.Distribution.Types.PackageVersionConstraint import PackageVersionConstraint  #78 (line in Coconut source)
from prelude.Distribution.Types.SetupBuildInfo import SetupBuildInfo  #79 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import VersionRange  #80 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import anyVersion  #80 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import withinRange  #80 (line in Coconut source)
from prelude.Distribution.Utils.Path import sameDirectory  #81 (line in Coconut source)
from prelude.Text.Parsec import chainl1  #82 (line in Coconut source)
from prelude.Text.Parsec import lazy  #82 (line in Coconut source)
from prelude.Text.Parsec import option  #82 (line in Coconut source)
from prelude.Text.Parsec import spaces  #82 (line in Coconut source)
from prelude.Text.Parsec import string  #82 (line in Coconut source)
from prelude.Text.Parsec import try_ as attempt  #83 (line in Coconut source)
from prelude.base.classes import mappend  #84 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #85 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #85 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #85 (line in Coconut source)
from prelude.base.types import Either  #86 (line in Coconut source)
from prelude.base.types import Just  #86 (line in Coconut source)
from prelude.base.types import Left  #86 (line in Coconut source)
from prelude.base.types import Nothing  #86 (line in Coconut source)
from prelude.base.types import Right  #86 (line in Coconut source)
from prelude.base.types import maybe  #86 (line in Coconut source)
from prelude.base.types import nothing  #86 (line in Coconut source)


def _runs(  #89 (line in Coconut source)
    compiler: CompilerInfo,  #90 (line in Coconut source)
    flavor: CompilerFlavor,  #91 (line in Coconut source)
    versions: T.Any  #92 (line in Coconut source)
    ) -> bool:  #93 (line in Coconut source)
    return any(  #94 (line in Coconut source)
        (found.flavor == flavor and withinRange(found.version, versions)  #95 (line in Coconut source)
        for found in [  #96 (line in Coconut source)
            compiler.compilerInfoId,  #97 (line in Coconut source)
            *compiler.compilerInfoCompat]))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runs)  #89 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def _with_system(system: OS, arch: Arch, compiler: CompilerInfo, variable: ConfVar) -> Either[FlagName, bool]:  #103 (line in Coconut source)
        """
    Whether something is so, or the flag that it depends on.
    """  #103 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #103 (line in Coconut source)
            if _coconut.isinstance(variable, _coconut.unhandled_data_type(OS_, 1)[0] or OS_) or _coconut.isinstance(variable, _coconut.unhandled_data_type(Arch_, 1)[0] or Arch_) or _coconut.isinstance(variable, _coconut.unhandled_data_type(Impl, 2)[0] or Impl) or _coconut.isinstance(variable, _coconut.unhandled_data_type(PackageFlag_, 1)[0] or PackageFlag_):  #103 (line in Coconut source)
                pass  #103 (line in Coconut source)
            else:  #103 (line in Coconut source)
                _coconut.match_must_be_total(variable)  #103 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, OS_, 'OS_', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Arch_, 'Arch_', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Impl, 'Impl', 2)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, PackageFlag_, 'PackageFlag_', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        if _coconut.isinstance(variable, OS_):  #114 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(OS_)(variable))[0]  #114 (line in Coconut source)
            return Right(_coconut_case_x_0 == system)  #114 (line in Coconut source)
        if _coconut.isinstance(variable, Arch_):  #115 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Arch_)(variable))[0]  #115 (line in Coconut source)
            return Right(_coconut_case_x_1 == arch)  #115 (line in Coconut source)
        if _coconut.isinstance(variable, Impl):  #116 (line in Coconut source)
            flavor = _coconut.data_fields_tuple(_coconut.fields_of(Impl)(variable))[0]  #116 (line in Coconut source)
            versions = _coconut.data_fields_tuple(_coconut.fields_of(Impl)(variable))[1]  #116 (line in Coconut source)
            return (Right(_runs(compiler, flavor, versions)))  #117 (line in Coconut source)
        if _coconut.isinstance(variable, PackageFlag_):  #119 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(PackageFlag_)(variable))[0]  #119 (line in Coconut source)
            return Left(name)  #119 (line in Coconut source)


        raise _coconut.NotImplementedError  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('4 system, arch, compiler, variable', {"system": 'OS', "arch": 'Arch', "compiler": 'CompilerInfo', "variable": 'ConfVar', "return": 'Either[FlagName, bool]'})  #103 (line in Coconut source)
    def _with_system(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        """
    Whether something is so, or the flag that it depends on.
    """  #103 (line in Coconut source)


        _coconut_match_check_0 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("system" not in _coconut_match_kwargs):  #114 (line in Coconut source)
                _coconut_match_set_name_system = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, OS_ if TYPE_CHECKING or _coconut_type(OS_) is _coconut_type else _coconut_checkable(OS_)):  #114 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, OS_, 'OS_', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_0 = True  #114 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #114 (line in Coconut source)
                        _coconut_match_check_0 = None  #114 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, OS_, 'OS_', 1, ())  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                system = _coconut_match_set_name_system  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x == system)  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("arch" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                _coconut_match_set_name_arch = _coconut_match_args[1]  #115 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[3]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Arch_ if TYPE_CHECKING or _coconut_type(Arch_) is _coconut_type else _coconut_checkable(Arch_)):  #115 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Arch_, 'Arch_', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_0 = True  #115 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #115 (line in Coconut source)
                        _coconut_match_check_0 = None  #115 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Arch_, 'Arch_', 1, ())  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                arch = _coconut_match_set_name_arch  #115 (line in Coconut source)
                x = _coconut_match_set_name_x  #115 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x == arch)  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("compiler" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                _coconut_match_set_name_compiler = _coconut_match_args[2]  #116 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Impl if TYPE_CHECKING or _coconut_type(Impl) is _coconut_type else _coconut_checkable(Impl)):  #116 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Impl, 'Impl', 2)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_flavor = _coconut_match_temp_5[0]  #116 (line in Coconut source)
                        _coconut_match_set_name_versions = _coconut_match_temp_5[1]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_0 = True  #116 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #116 (line in Coconut source)
                        _coconut_match_check_0 = None  #116 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Impl, 'Impl', 2, ())  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)
                compiler = _coconut_match_set_name_compiler  #116 (line in Coconut source)
                flavor = _coconut_match_set_name_flavor  #116 (line in Coconut source)
                versions = _coconut_match_set_name_versions  #116 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_runs(compiler, flavor, versions))  #117 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            if _coconut_match_args_len == 4:  #119 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, PackageFlag_ if TYPE_CHECKING or _coconut_type(PackageFlag_) is _coconut_type else _coconut_checkable(PackageFlag_)):  #119 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, PackageFlag_, 'PackageFlag_', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_0 = True  #119 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #119 (line in Coconut source)
                        _coconut_match_check_0 = None  #119 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, PackageFlag_, 'PackageFlag_', 1, ())  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                name = _coconut_match_set_name_name  #119 (line in Coconut source)

                return _coconut_tail_call_of(Left)(name)  #119 (line in Coconut source)



        if not _coconut_match_check_0:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_system', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #103 (line in Coconut source)




@_coconut_tco  #122 (line in Coconut source)
def simplifyWithSysParams(  #122 (line in Coconut source)
    system: OS,  #123 (line in Coconut source)
    arch: Arch,  #124 (line in Coconut source)
    compiler: CompilerInfo,  #125 (line in Coconut source)
    condition: Condition[ConfVar]) -> (  #126 (line in Coconut source)
    _coconut.typing.Tuple[Condition[FlagName], _coconut.typing.Sequence[FlagName]]):  #127 (line in Coconut source)
    """
    simplifyWithSysParams :: OS -> Arch -> CompilerInfo -> Condition ConfVar
        -> (Condition FlagName, [FlagName])
    -- a condition that's only about flags, and those flags
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(simplifyCondition)(condition, _coconut_partial(_with_system, system, arch, compiler))  #133 (line in Coconut source)


# Conditions as text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplifyWithSysParams)  #122 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _word(s: str) -> ParsecParser[str]:  #139 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a))(attempt(string(s)), spaces)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word)  #139 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _call(name: str, p: ParsecParser[ConfVar]) -> ParsecParser[Condition[ConfVar]]:  #142 (line in Coconut source)
    return _coconut_tail_call_of(((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(_word(name), _word("(")), p), spaces), _word(")"))).__fmap__)(Var)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #142 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _joined(op: str, join: T.Any, p: ParsecParser[T.Any]) -> ParsecParser[T.Any]:  #146 (line in Coconut source)
    return _coconut_tail_call_of(chainl1)(p, _word(op).__fmap__(const(join)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #146 (line in Coconut source)


_simple: ParsecParser[Condition[ConfVar]] = ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #150 (line in Coconut source)
    attempt((_coconut_op_U3c_U2a)(parsec(bool).__fmap__(Lit), spaces)), ((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(  #151 (line in Coconut source)
    _word("("), lazy(lambda: parseCondition)), _word(")")))), ((_coconut_op_U2a_U3e)(  #152 (line in Coconut source)
    _word("!"), lazy(lambda: _simple).__fmap__(CNot)))),  #153 (line in Coconut source)
    _call("os", parsec(OS).__fmap__(OS_))),  #154 (line in Coconut source)
    _call("arch", parsec(Arch).__fmap__(Arch_))),  #155 (line in Coconut source)
    _call(  #156 (line in Coconut source)
        "flag",  #157 (line in Coconut source)
        munch1(lambda c: c.isalnum() or c in "_-").__fmap__(  #158 (line in Coconut source)
            lambda name: PackageFlag_(FlagName(name.lower()))))),  #159 (line in Coconut source)
    _call(  #162 (line in Coconut source)
        "impl",  #163 (line in Coconut source)
        parsec(CompilerFlavor).__bind__(  #164 (line in Coconut source)
            lambda flavor: ((_coconut_op_U2a_U3e)(spaces, option(anyVersion, parsec(VersionRange)))).__fmap__(  #165 (line in Coconut source)
                _coconut_partial(Impl, flavor))))))  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)

#: parseCondition :: CabalParsing m => m (Condition ConfVar)
#: -- a condition of an if section
parseCondition: ParsecParser[Condition[ConfVar]] = ((_coconut_op_U2a_U3e)(  #174 (line in Coconut source)
    spaces, _joined("||", COr, _joined("&&", CAnd, _simple))))  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #174 (line in Coconut source)

# Choosing flags:


class _Part(_coconut.NamedTuple("_Part", [("component", '_coconut.typing.Optional[Component]')])):  #181 (line in Coconut source)
    """
    A component, or nothing, which nothing needs.
    """  #184 (line in Coconut source)

    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('component',)  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        component: _coconut.typing.Optional[Component]  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (component,) = _coconut.data_field_getters(1)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
    def __new__(cls, component: _coconut.typing.Optional[Component]=None):  #181 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (component,))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #181 (line in Coconut source)
        _field_defaults = {"component": __new__.__defaults__[0]}  #181 (line in Coconut source)

    def __mappend__(self, other: _Part) -> _Part:  #186 (line in Coconut source)
        return self if other.component is None else other if self.component is None else _Part(  #187 (line in Coconut source)
            _joined_components(self.component, other.component))  #188 (line in Coconut source)


    @staticmethod  #191 (line in Coconut source)
    def __mempty__() -> _Part:  #192 (line in Coconut source)
        return _Part()  #192 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('component',))  #192 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def _joined_components(a: Component, b: Component) -> Component:  #195 (line in Coconut source)
    if type(a) is type(b):  #197 (line in Coconut source)
        return T.cast(T.Any, type(a))(mappend(tuple(a)[0], tuple(b)[0]))  #196 (line in Coconut source)
    return _coconut_tail_call_of(cabalBug)("Cannot combine incompatible tags")  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined_components)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def _info_of(part: _Part) -> BuildInfo:  #202 (line in Coconut source)
    if part.component is None:  #203 (line in Coconut source)
        return _coconut_tail_call_of(BuildInfo)()  #203 (line in Coconut source)
    return _coconut_tail_call_of(view)(buildInfo, part.component)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_info_of)  #202 (line in Coconut source)


def _with_info(part: _Part, change: _coconut.typing.Callable[[BuildInfo], BuildInfo]) -> _Part:  #206 (line in Coconut source)
    return part if part.component is None else _Part(over(buildInfo, change, part.component))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_info)  #206 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def _without_dependencies(part: _Part) -> _Part:  #210 (line in Coconut source)
    return _coconut_tail_call_of(_with_info)(part, ((lambda _coconut_obj: _coconut_obj._replace(targetBuildDepends=[])) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", targetBuildDepends=[])))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_dependencies)  #210 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #214 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #214 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def addBuildableCondition(  #214 (line in Coconut source)
    info: _coconut.typing.Callable[[_coconut_typevar_A_0], BuildInfo],  #215 (line in Coconut source)
    tree: CondTree[_coconut_typevar_V_0, _coconut_typevar_A_0],  #216 (line in Coconut source)
    empty:  #217 (line in Coconut source)
    _coconut_typevar_A_0) -> CondTree[_coconut_typevar_V_0, _coconut_typevar_A_0]:  #218 (line in Coconut source)
    """
    addBuildableCondition :: (Eq v, Monoid a) => (a -> BuildInfo) -> CondTree v a -> CondTree v a
    -- what only has something in it when it can be built; empty is the monoid's
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(_if_buildable)(extractCondition(lambda x: info(x).buildable, tree), tree, None, empty)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBuildableCondition)  #214 (line in Coconut source)


if TYPE_CHECKING:  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    def _if_buildable(condition: Condition[T.Any], tree: CondTree[T.Any, T.Any], other: _coconut.typing.Optional[CondTree[T.Any, T.Any]], empty: T.Any) -> CondTree[T.Any, T.Any]:  #226 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Lit, 'Lit', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Lit, 'Lit', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Lit, 'Lit', 1)  # type: _coconut_matched_fields  #235 (line in Coconut source)
        if _coconut.isinstance(condition, Lit) and _coconut.bool():  #233 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Lit)(condition))[0]  #233 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.bool) and _coconut_case_item_0 is True  #233 (line in Coconut source)
            return tree  #233 (line in Coconut source)
        _coconut_case_item_1 = condition  #234 (line in Coconut source)
        _coconut_case_item_2 = other  #234 (line in Coconut source)
        if _coconut.bool():  #234 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Lit)  #234 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Lit)(_coconut_case_item_1))[0]  #234 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.bool) and _coconut_case_item_3 is False  #234 (line in Coconut source)
            assert _coconut_case_item_2 is None  #234 (line in Coconut source)
            return CondTree(empty)  #234 (line in Coconut source)
        if _coconut.isinstance(condition, Lit) and _coconut.bool():  #235 (line in Coconut source)
            _coconut_case_other_0 = _coconut_sentinel  #235 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Lit)(condition))[0]  #235 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.bool) and _coconut_case_item_4 is False  #235 (line in Coconut source)
            return _coconut_case_other_0  #235 (line in Coconut source)
        if other is None:  #236 (line in Coconut source)
            _coconut_case_condition_0 = _coconut_sentinel  #236 (line in Coconut source)
            return CondTree(empty, [condIfThen(_coconut_case_condition_0, tree),])  #236 (line in Coconut source)
        _coconut_case_condition_1 = _coconut_sentinel  #237 (line in Coconut source)
        return (  #237 (line in Coconut source)
            CondTree(empty, [condIfThenElse(_coconut_case_condition_1, tree, other),]))  #238 (line in Coconut source)


else:  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    @_coconut_match_params('0 condition, tree, other, empty', {"condition": 'Condition[T.Any]', "tree": 'CondTree[T.Any, T.Any]', "other": '_coconut.typing.Optional[CondTree[T.Any, T.Any]]', "empty": 'T.Any', "return": 'CondTree[T.Any, T.Any]'})  #226 (line in Coconut source)
    def _if_buildable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #226 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #226 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #226 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #226 (line in Coconut source)
        if not TYPE_CHECKING:  #226 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_sentinel  #226 (line in Coconut source)
        if not _coconut_match_check_1:  #233 (line in Coconut source)
            if not TYPE_CHECKING:  #233 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Lit if TYPE_CHECKING or _coconut_type(Lit) is _coconut_type else _coconut_checkable(Lit))) if _coconut_match_args_len == 4 else False  #233 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #233 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tree" not in _coconut_match_kwargs):  #233 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #233 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_args[1]  #233 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, Lit if TYPE_CHECKING or _coconut_type(Lit) is _coconut_type else _coconut_checkable(Lit))):  #233 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_9, Lit, 'Lit', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                        if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_8[0] == True):  #233 (line in Coconut source)
                            if not _coconut_match_kwargs:  #233 (line in Coconut source)
                                _coconut_match_check_1 = True  #233 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #233 (line in Coconut source)
                            _coconut_match_check_1 = None  #233 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_9, Lit, 'Lit', 1, ())  #233 (line in Coconut source)
                if _coconut_match_check_1:  #233 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #233 (line in Coconut source)

                    return tree  #233 (line in Coconut source)

        if not _coconut_match_check_1:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("empty" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                if _coconut_match_args[2] is None:  #234 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #234 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("empty")  #234 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_8 is _coconut_match_temp_10 or _coconut.isinstance(_coconut_match_temp_10, Lit if TYPE_CHECKING or _coconut_type(Lit) is _coconut_type else _coconut_checkable(Lit))):  #234 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Lit, 'Lit', 1) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_10 else _coconut_match_temp_10  # type: _coconut_matched_fields  #234 (line in Coconut source)
                        _coconut_match_set_name_empty = _coconut_match_temp_11  #234 (line in Coconut source)
                        if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_12[0] == False):  #234 (line in Coconut source)
                            if not _coconut_match_kwargs:  #234 (line in Coconut source)
                                _coconut_match_check_1 = True  #234 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #234 (line in Coconut source)
                            _coconut_match_check_1 = None  #234 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_10, Lit, 'Lit', 1, ())  #234 (line in Coconut source)
            if _coconut_match_check_1:  #234 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #234 (line in Coconut source)

                return _coconut_tail_call_of(CondTree)(empty)  #234 (line in Coconut source)

        if not _coconut_match_check_1:  #235 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #235 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #235 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("other" not in _coconut_match_kwargs):  #235 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #235 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_args[2]  #235 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, Lit if TYPE_CHECKING or _coconut_type(Lit) is _coconut_type else _coconut_checkable(Lit))):  #235 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Lit, 'Lit', 1) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_13 else _coconut_match_temp_13  # type: _coconut_matched_fields  #235 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_14[0] == False):  #235 (line in Coconut source)
                            if not _coconut_match_kwargs:  #235 (line in Coconut source)
                                _coconut_match_check_1 = True  #235 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #235 (line in Coconut source)
                            _coconut_match_check_1 = None  #235 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_13, Lit, 'Lit', 1, ())  #235 (line in Coconut source)
                if _coconut_match_check_1:  #235 (line in Coconut source)
                    other = _coconut_match_set_name_other  #235 (line in Coconut source)

                    return other  #235 (line in Coconut source)

        if not _coconut_match_check_1:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("condition" not in _coconut_match_kwargs) and ("tree" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("empty" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                if _coconut_match_args[2] is None:  #236 (line in Coconut source)
                    _coconut_match_set_name_condition = _coconut_match_args[0]  #236 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_args[1]  #236 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("empty")  #236 (line in Coconut source)
                    _coconut_match_set_name_empty = _coconut_match_temp_15  #236 (line in Coconut source)
                    if not _coconut_match_kwargs:  #236 (line in Coconut source)
                        _coconut_match_check_1 = True  #236 (line in Coconut source)
            if _coconut_match_check_1:  #236 (line in Coconut source)
                condition = _coconut_match_set_name_condition  #236 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #236 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #236 (line in Coconut source)

                return _coconut_tail_call_of(CondTree)(empty, [condIfThen(condition, tree),])  #236 (line in Coconut source)

        if not _coconut_match_check_1:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #237 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("condition" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tree" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("other" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("empty" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("condition")  #237 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tree")  #237 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("other")  #237 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("empty")  #237 (line in Coconut source)
                _coconut_match_set_name_condition = _coconut_match_temp_16  #237 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_17  #237 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_18  #237 (line in Coconut source)
                _coconut_match_set_name_empty = _coconut_match_temp_19  #237 (line in Coconut source)
                if not _coconut_match_kwargs:  #237 (line in Coconut source)
                    _coconut_match_check_1 = True  #237 (line in Coconut source)
            if _coconut_match_check_1:  #237 (line in Coconut source)
                condition = _coconut_match_set_name_condition  #237 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #237 (line in Coconut source)
                other = _coconut_match_set_name_other  #237 (line in Coconut source)
                empty = _coconut_match_set_name_empty  #237 (line in Coconut source)

                return _coconut_tail_call_of(CondTree)(empty, [condIfThenElse(condition, tree, other),])  #238 (line in Coconut source)



        if not _coconut_match_check_1:  #226 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _if_buildable', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #226 (line in Coconut source)




@_coconut_tco  #242 (line in Coconut source)
def _only_buildable(tree: CondTree[FlagName, _Part]) -> CondTree[FlagName, _Part]:  #242 (line in Coconut source)
    return _coconut_tail_call_of(_if_buildable)(  #243 (line in Coconut source)
        extractCondition(lambda part: _info_of(part).buildable, tree),  #244 (line in Coconut source)
        tree,  #245 (line in Coconut source)
        mapTreeData(_without_dependencies, tree),  #246 (line in Coconut source)
        _Part())  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only_buildable)  #242 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _known_flag(flags: FlagAssignment, name: FlagName) -> Either[FlagName, bool]:  #251 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(Left(name), Right, lookupFlagAssignment(name, flags))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_known_flag)  #251 (line in Coconut source)


def _chosen_parts(  #255 (line in Coconut source)
    trees: _coconut.typing.Sequence[CondTree[FlagName, _Part]],  #256 (line in Coconut source)
    constraints: _coconut.typing.Sequence[PackageVersionConstraint],  #257 (line in Coconut source)
    flags: FlagAssignment) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[DependencyMap, _Part])]:  #258 (line in Coconut source)
    return [(  #260 (line in Coconut source)
            constrainBy(toDepMap(_info_of(part).targetBuildDepends), constraints),  #262 (line in Coconut source)
            part)  #263 (line in Coconut source)
        for tree in trees  #265 (line in Coconut source)
        for part in [simplifyCondTree(_coconut_partial(_known_flag, flags), tree),]]  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chosen_parts)  #255 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def _is_requested(requested: AnyComponentRequestedSpec, part: _Part) -> bool:  #270 (line in Coconut source)
    if part.component is None:  #271 (line in Coconut source)
        return True  #271 (line in Coconut source)
    return _coconut_tail_call_of(componentNameRequested)(requested, componentName(part.component))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_requested)  #270 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def _explore(  #276 (line in Coconut source)
    choose: _coconut.typing.Callable[[FlagAssignment], _coconut.typing.Sequence[(_coconut.typing.Tuple[DependencyMap, _Part])]],  #277 (line in Coconut source)
    missing: _coconut.typing.Callable[[_coconut.typing.Sequence[(_coconut.typing.Tuple[DependencyMap, _Part])]], _coconut.typing.Sequence[MissingDependency]],  #278 (line in Coconut source)
    choices: _coconut.typing.Sequence[(_coconut.typing.Tuple[FlagName, _coconut.typing.Sequence[bool]])],  #279 (line in Coconut source)
    flags: FlagAssignment  #280 (line in Coconut source)
    ) -> Either[_coconut.typing.Sequence[MissingDependency], (_coconut.typing.Tuple[_coconut.typing.Sequence[(_coconut.typing.Tuple[DependencyMap, _Part])], FlagAssignment])]:  #281 (line in Coconut source)
    """
    Tries the flags' values in order, but no further ones once something's
    missing, as more flags only need more.
    """  #285 (line in Coconut source)
    chosen = choose(flags)  #286 (line in Coconut source)
    absent = missing(chosen)  #287 (line in Coconut source)
    if absent:  #288 (line in Coconut source)
        return _coconut_tail_call_of(Left)(absent)  #289 (line in Coconut source)
    if not choices:  #290 (line in Coconut source)
        return _coconut_tail_call_of(Right)((chosen, flags))  #291 (line in Coconut source)
    (name, values), *others = choices  #292 (line in Coconut source)
    return _coconut_tail_call_of(_first_right)((  #293 (line in Coconut source)
            _explore(choose, missing, others, insertFlagAssignment(name, value, flags))  #295 (line in Coconut source)
            for value in values), [])  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_explore)  #276 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def _first_right(results: T.Iterator[T.Any], failures: T.List[T.Any]) -> T.Any:  #302 (line in Coconut source)

    while True:  #302 (line in Coconut source)
        _coconut_case_match_to_0 = next(results, None)  # the first that worked, or everything that was missing  #303 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #305 (line in Coconut source)
        if TYPE_CHECKING:  #305 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #305 (line in Coconut source)
        if _coconut_case_match_to_0 is None:  #305 (line in Coconut source)
            _coconut_case_match_check_0 = True  #305 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #305 (line in Coconut source)
            return _coconut_tail_call_of(Left)(failures)  #305 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #306 (line in Coconut source)
            if TYPE_CHECKING:  #306 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #306 (line in Coconut source)
                _coconut_match_set_name_more = _coconut.unmatched  #306 (line in Coconut source)
                more = _coconut.unmatched  #306 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #306 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                if _coconut_match_temp_20 is not None:  #306 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut_match_temp_20[0]  #306 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #306 (line in Coconut source)
            if _coconut_case_match_check_0:  #306 (line in Coconut source)
                more = _coconut_match_set_name_more  #306 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #306 (line in Coconut source)
                try:  #306 (line in Coconut source)
                    _coconut_tre_check_0 = _first_right is _coconut_recursive_func_0  #306 (line in Coconut source)
                except _coconut.NameError:  #306 (line in Coconut source)
                    _coconut_tre_check_0 = False  #306 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #306 (line in Coconut source)
                    (results, failures,) = (results, [*failures, *more],)  #306 (line in Coconut source)
                    continue  #306 (line in Coconut source)
                else:  #306 (line in Coconut source)
                    return _coconut_tail_call_of(_first_right)(results, [*failures, *more])  #306 (line in Coconut source)

        if TYPE_CHECKING:  #307 (line in Coconut source)
            found = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #307 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) and _coconut_case_match_to_0 is not None  #307 (line in Coconut source)
        found = _coconut_case_match_to_0  #307 (line in Coconut source)
        return found  #307 (line in Coconut source)
        return None  #302 (line in Coconut source)


_coconut_recursive_func_0 = _first_right  #302 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_right)  #302 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def finalizePD(  #310 (line in Coconut source)
    flags: FlagAssignment,  #311 (line in Coconut source)
    requested: AnyComponentRequestedSpec,  #312 (line in Coconut source)
    satisfied: _coconut.typing.Callable[[Dependency], DependencySatisfaction],  #313 (line in Coconut source)
    platform: Platform,  #314 (line in Coconut source)
    compiler: CompilerInfo,  #315 (line in Coconut source)
    constraints: _coconut.typing.Sequence[PackageVersionConstraint],  #316 (line in Coconut source)
    generic: GenericPackageDescription  #317 (line in Coconut source)
    ) -> Either[_coconut.typing.Sequence[MissingDependency], (_coconut.typing.Tuple[PackageDescription, FlagAssignment])]:  #318 (line in Coconut source)
    """
    finalizePD :: FlagAssignment -> ComponentRequestedSpec
        -> (Dependency -> DependencySatisfaction) -> Platform -> CompilerInfo
        -> [PackageVersionConstraint] -> GenericPackageDescription
        -> Either [MissingDependency] (PackageDescription, FlagAssignment)
    -- a package without any conditions, with flags for which everything that it
    --  needs is there. Each flag's default is tried first
    """  #326 (line in Coconut source)
    _coconut_where_simplify_0 = lambda condition: (  #356 (line in Coconut source)
        simplifyWithSysParams(platform.system, platform.arch, compiler, condition)[0])  #357 (line in Coconut source)
    _coconut_where_trees_0 = [  #359 (line in Coconut source)
        _only_buildable(mapCondTree(_Part, _coconut_where_simplify_0, tree))  #360 (line in Coconut source)
        for tree in _component_trees(generic)]  #361 (line in Coconut source)


    if TYPE_CHECKING:  #327 (line in Coconut source)
        _coconut_lambda_0 = (  #352 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #351 (line in Coconut source)
                _put_together(generic.packageDescription, chosen),  #352 (line in Coconut source)
                found)) for  #353 (line in Coconut source)
            [chosen, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #351 (line in Coconut source)
    else:  #327 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #327 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)
            if TYPE_CHECKING:  #327 (line in Coconut source)
                _coconut_match_set_name_chosen = _coconut.unmatched  #327 (line in Coconut source)
                _coconut_match_set_name_found = _coconut.unmatched  #327 (line in Coconut source)
                chosen = _coconut.unmatched  #327 (line in Coconut source)
                found = _coconut.unmatched  #327 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #352 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #327 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((chosen, found))', _coconut_match_args, _coconut_match_kwargs)  #327 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_args[0]  #327 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2)):  #327 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((chosen, found))', _coconut_match_args, _coconut_match_kwargs)  #327 (line in Coconut source)
            _coconut_match_set_name_chosen = _coconut_match_temp_21[0]  #327 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_21[1]  #327 (line in Coconut source)
            if _coconut_match_kwargs:  #327 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((chosen, found))', _coconut_match_args, _coconut_match_kwargs)  #327 (line in Coconut source)
            chosen = _coconut_match_set_name_chosen  #327 (line in Coconut source)
            found = _coconut_match_set_name_found  #327 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #327 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((chosen, found))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #327 (line in Coconut source)
            return (_put_together(generic.packageDescription, chosen),  #352 (line in Coconut source)
                    found)  #353 (line in Coconut source)

    return _coconut_tail_call_of(_explore(  #327 (line in Coconut source)
        _coconut_partial(_chosen_parts, _coconut_where_trees_0, constraints),  #328 (line in Coconut source)
        lambda chosen: [  #329 (line in Coconut source)
            MissingDependency(dependency, answer.reason)  #330 (line in Coconut source)
            for dependency in fromDepMap(  #331 (line in Coconut source)
                reduce(  #332 (line in Coconut source)
                    mappend, [  #333 (line in Coconut source)
                        needed  #335 (line in Coconut source)
                        for needed, part in chosen  #336 (line in Coconut source)
                        if _is_requested(requested, part)],  #337 (line in Coconut source)
                    toDepMap([])))  #339 (line in Coconut source)
            for answer in [satisfied(dependency),] if  #342 (line in Coconut source)
            (isinstance)(answer, Unsatisfied)], [  #343 (line in Coconut source)
            (flag.flagName, _flag_choices(flags, flag))  #346 (line in Coconut source)
            for flag in generic.genPackageFlags],  #347 (line in Coconut source)
        mkFlagAssignment([])  #349 (line in Coconut source)
        ).__fmap__)(  #350 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((  #351 (line in Coconut source)
            _put_together(generic.packageDescription, chosen),  #352 (line in Coconut source)
            found)) for  #353 (line in Coconut source)
        [chosen, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #351 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalizePD)  #310 (line in Coconut source)


def _flag_choices(flags: FlagAssignment, flag: PackageFlag) -> _coconut.typing.Sequence[bool]:  #365 (line in Coconut source)
    _coconut_case_match_to_1 = lookupFlagAssignment(flag.flagName, flags)  #366 (line in Coconut source)
    if not TYPE_CHECKING:  #367 (line in Coconut source)
        _coconut_match_temp_22 = _coconut_sentinel  #367 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #367 (line in Coconut source)
    if TYPE_CHECKING:  #367 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #367 (line in Coconut source)
        _coconut_match_set_name_value = _coconut.unmatched  #367 (line in Coconut source)
        value = _coconut.unmatched  #367 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #367 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #367 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #367 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_23[0]  #367 (line in Coconut source)
            _coconut_case_match_check_1 = True  #367 (line in Coconut source)
    if _coconut_case_match_check_1:  #367 (line in Coconut source)
        value = _coconut_match_set_name_value  #367 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #367 (line in Coconut source)
        return [value,]  #367 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #368 (line in Coconut source)
        if TYPE_CHECKING:  #368 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #368 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #368 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #368 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #368 (line in Coconut source)
                _coconut_case_match_check_1 = True  #368 (line in Coconut source)
        if _coconut_case_match_check_1 and not (flag.flagManual):  #368 (line in Coconut source)
            _coconut_case_match_check_1 = False  #368 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #368 (line in Coconut source)
            if TYPE_CHECKING:  #368 (line in Coconut source)
                assert flag.flagManual  #368 (line in Coconut source)
            return [flag.flagDefault,]  #368 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #369 (line in Coconut source)
        if TYPE_CHECKING:  #369 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #369 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_match_temp_22 is _coconut_case_match_to_1 or _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #369 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0) if TYPE_CHECKING or _coconut_match_temp_22 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #369 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #369 (line in Coconut source)
                _coconut_case_match_check_1 = True  #369 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #369 (line in Coconut source)
            return [flag.flagDefault, not flag.flagDefault]  #369 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #366 (line in Coconut source)
        if TYPE_CHECKING:  #366 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #366 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #366 (line in Coconut source)
                _coconut.match_already_handled()  #366 (line in Coconut source)
            else:  #366 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #366 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #366 (line in Coconut source)

    raise _coconut_MatchError('match lookupFlagAssignment(flag.flagName, flags):', _coconut_case_match_to_1)  #366 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flag_choices)  #365 (line in Coconut source)


def _named(make: T.Any, field: str, trees: T.Any) -> _coconut.typing.Sequence[CondTree[ConfVar, Component]]:  #372 (line in Coconut source)
    _coconut_where_key_0 = LSubLibName if field == "libName" else ident  #377 (line in Coconut source)


    return [  #373 (line in Coconut source)
        mapTreeData(lambda x: make(x._replace(**{field: _coconut_where_key_0(name)})), tree)  #374 (line in Coconut source)
        for name, tree in trees]  #375 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #372 (line in Coconut source)


def _component_trees(  #380 (line in Coconut source)
    generic: GenericPackageDescription) -> _coconut.typing.Sequence[CondTree[ConfVar, Component]]:  #381 (line in Coconut source)
    return [  #383 (line in Coconut source)
        *(mapTreeData(CLib, tree) for tree in generic.condLibrary),  #384 (line in Coconut source)
        *_named(CLib, "libName", generic.condSubLibraries),  #385 (line in Coconut source)
        *_named(CFLib, "foreignLibName", generic.condForeignLibs),  #386 (line in Coconut source)
        *_named(CExe, "exeName", generic.condExecutables),  #387 (line in Coconut source)
        *_named(CTest, "testName", generic.condTestSuites),  #388 (line in Coconut source)
        *_named(CBench, "benchmarkName", generic.condBenchmarks)]  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_component_trees)  #380 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def _fill_in(component: T.Any) -> T.Any:  #393 (line in Coconut source)
    """
    A component whose modules are in the package's directory, if it doesn't say
    where they are.
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(over)(  #398 (line in Coconut source)
        buildInfo,  #399 (line in Coconut source)
        lambda info: info  #400 (line in Coconut source)
        if info.hsSourceDirs  #401 (line in Coconut source)
        else info._replace(hsSourceDirs=[sameDirectory,]),  #402 (line in Coconut source)
        component)  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill_in)  #393 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def _put_together(  #407 (line in Coconut source)
    package: PackageDescription,  #408 (line in Coconut source)
    chosen: _coconut.typing.Sequence[(_coconut.typing.Tuple[DependencyMap, _Part])]  #409 (line in Coconut source)
    ) -> PackageDescription:  #410 (line in Coconut source)
    components = [  #411 (line in Coconut source)
        _fill_in(set_(targetBuildDepends, fromDepMap(needed), part.component))  #412 (line in Coconut source)
        for needed, part in chosen  #413 (line in Coconut source)
        if part.component is not None]  #414 (line in Coconut source)
    of: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]] = lambda kind: [  #416 (line in Coconut source)
        tuple(component)[0] for component in components if (isinstance)(component, kind)]  #417 (line in Coconut source)
    main = [library for library in of(CLib) if library.libName == LMainLibName()]  #419 (line in Coconut source)
    names = [  #420 (line in Coconut source)
        prettyShow(name)  #421 (line in Coconut source)
        for name in [  #422 (line in Coconut source)
            *(x.libName.name for x in of(CLib) if x.libName != LMainLibName()),  #423 (line in Coconut source)
            *map(((lambda _coconut_obj: _coconut_obj.foreignLibName) if TYPE_CHECKING else _coconut.operator.attrgetter("foreignLibName")), of(CFLib)),  #424 (line in Coconut source)
            *map(((lambda _coconut_obj: _coconut_obj.exeName) if TYPE_CHECKING else _coconut.operator.attrgetter("exeName")), of(CExe)),  #425 (line in Coconut source)
            *map(((lambda _coconut_obj: _coconut_obj.testName) if TYPE_CHECKING else _coconut.operator.attrgetter("testName")), of(CTest)),  #426 (line in Coconut source)
            *map(((lambda _coconut_obj: _coconut_obj.benchmarkName) if TYPE_CHECKING else _coconut.operator.attrgetter("benchmarkName")), of(CBench))]]  #427 (line in Coconut source)
    twice = [name for i, name in enumerate(names) if name in names[:i]]  #430 (line in Coconut source)
    if twice:  #431 (line in Coconut source)
        userBug(f"There exist several components with the same name: '{twice[0]}'")  #432 (line in Coconut source)
    return _coconut_tail_call_of(package._replace)(  #433 (line in Coconut source)
        library=Just(main[0]) if main else nothing,  #434 (line in Coconut source)
        subLibraries=[  #435 (line in Coconut source)
            library._replace(libExposed=False)  #436 (line in Coconut source)
            for library in of(CLib)  #437 (line in Coconut source)
            if library.libName != LMainLibName()],  #438 (line in Coconut source)
        foreignLibs=of(CFLib),  #440 (line in Coconut source)
        executables=of(CExe),  #441 (line in Coconut source)
        testSuites=of(CTest),  #442 (line in Coconut source)
        benchmarks=of(CBench))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_together)  #407 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def flattenPackageDescription(generic: GenericPackageDescription) -> PackageDescription:  #447 (line in Coconut source)
    """
    flattenPackageDescription :: GenericPackageDescription -> PackageDescription
    -- with everything that could apply under some conditions, which needn't make
    --  any sense together
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(generic.packageDescription._replace)(  #453 (line in Coconut source)
        library=generic.condLibrary.__fmap__(  #454 (line in Coconut source)
            lambda tree: _flat(tree)._replace(libName=LMainLibName())),  #455 (line in Coconut source)
        subLibraries=[  #457 (line in Coconut source)
            _flat(tree)._replace(libName=LSubLibName(name), libExposed=False)  #458 (line in Coconut source)
            for name, tree in reversed(generic.condSubLibraries)],  #459 (line in Coconut source)
        foreignLibs=_flat_all("foreignLibName", generic.condForeignLibs),  #461 (line in Coconut source)
        executables=_flat_all("exeName", generic.condExecutables),  #462 (line in Coconut source)
        testSuites=_flat_all("testName", generic.condTestSuites),  #463 (line in Coconut source)
        benchmarks=_flat_all("benchmarkName", generic.condBenchmarks))  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenPackageDescription)  #447 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def _flat(tree: CondTree[ConfVar, T.Any]) -> T.Any:  #468 (line in Coconut source)
    return _coconut_tail_call_of(_fill_in)(ignoreConditions(tree))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat)  #468 (line in Coconut source)


def _flat_all(field: str, trees: T.Any) -> T.Any:  #471 (line in Coconut source)
    # the last one comes first
    return [_flat(tree)._replace(**{field: name}) for name, tree in reversed(trees)]  #473 (line in Coconut source)


# Looking at conditions, and changing what's in all of them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_all)  #471 (line in Coconut source)


def freeVars(tree: CondTree[ConfVar, T.Any]) -> _coconut.typing.Sequence[FlagName]:  #479 (line in Coconut source)
    """
    freeVars :: CondTree ConfVar a -> [FlagName]
    -- the flags that it depends on
    """  #483 (line in Coconut source)
    return [  #484 (line in Coconut source)
        flag  #485 (line in Coconut source)
        for branch in tree.condTreeComponents  #486 (line in Coconut source)
        for flag in [*(  #487 (line in Coconut source)
                variable.flag  #489 (line in Coconut source)
                for variable in branch.condBranchCondition  #490 (line in Coconut source)
                if (isinstance)(variable, PackageFlag_)), *(  #491 (line in Coconut source)
                flag  #494 (line in Coconut source)
                for part in [branch.condBranchIfTrue, *branch.condBranchIfFalse]  #495 (line in Coconut source)
                for flag in freeVars(part))]]  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeVars)  #479 (line in Coconut source)


def extractConditions(  #502 (line in Coconut source)
    pred: _coconut.typing.Callable[[BuildInfo], bool],  #503 (line in Coconut source)
    generic: GenericPackageDescription) -> _coconut.typing.Sequence[Condition[ConfVar]]:  #504 (line in Coconut source)
    """
    extractConditions :: (BuildInfo -> Bool) -> GenericPackageDescription -> [Condition ConfVar]
    -- when each component satisfies a predicate
    """  #509 (line in Coconut source)
    return [  #510 (line in Coconut source)
        extractCondition(lambda part: pred(view(buildInfo, part)), tree)  #511 (line in Coconut source)
        for tree in [  #512 (line in Coconut source)
            *generic.condLibrary, *(  #513 (line in Coconut source)
                tree  #515 (line in Coconut source)
                for trees in [  #516 (line in Coconut source)
                    generic.condSubLibraries,  #517 (line in Coconut source)
                    generic.condExecutables,  #518 (line in Coconut source)
                    generic.condTestSuites,  #519 (line in Coconut source)
                    generic.condBenchmarks]  #520 (line in Coconut source)
                for _, tree in trees)]]  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractConditions)  #502 (line in Coconut source)


@_coconut_tco  #528 (line in Coconut source)
def transformAllBuildInfos(  #528 (line in Coconut source)
    on_info: _coconut.typing.Callable[[BuildInfo], BuildInfo],  #529 (line in Coconut source)
    on_setup: _coconut.typing.Callable[[SetupBuildInfo], SetupBuildInfo],  #530 (line in Coconut source)
    generic: GenericPackageDescription  #531 (line in Coconut source)
    ) -> GenericPackageDescription:  #532 (line in Coconut source)
    """
    transformAllBuildInfos :: (BuildInfo -> BuildInfo) -> (SetupBuildInfo -> SetupBuildInfo)
        -> GenericPackageDescription -> GenericPackageDescription
    """  #536 (line in Coconut source)
    _coconut_where_changed_0: GenericPackageDescription = over(traverseBuildInfos, on_info, generic)  #542 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_changed_0._replace)(  #537 (line in Coconut source)
        packageDescription=_coconut_where_changed_0.packageDescription._replace(  #538 (line in Coconut source)
            setupBuildInfo=_coconut_where_changed_0.packageDescription.setupBuildInfo.__fmap__(on_setup)))  #539 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformAllBuildInfos)  #528 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def transformAllBuildDependsN(  #545 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.typing.Sequence[Dependency]], _coconut.typing.Sequence[Dependency]],  #546 (line in Coconut source)
    generic: GenericPackageDescription  #547 (line in Coconut source)
    ) -> GenericPackageDescription:  #548 (line in Coconut source)
    """
    transformAllBuildDependsN :: ([Dependency] -> [Dependency])
        -> GenericPackageDescription -> GenericPackageDescription
    """  #552 (line in Coconut source)
    return _coconut_tail_call_of(transformAllBuildInfos)(  #553 (line in Coconut source)
        lambda info: info._replace(targetBuildDepends=func(info.targetBuildDepends)),  #554 (line in Coconut source)
        lambda setup: setup._replace(setupDepends=func(setup.setupDepends)),  #555 (line in Coconut source)
        generic)  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformAllBuildDependsN)  #545 (line in Coconut source)


@_coconut_tco  #560 (line in Coconut source)
def transformAllBuildDepends(  #560 (line in Coconut source)
    func: _coconut.typing.Callable[[Dependency], Dependency],  #561 (line in Coconut source)
    generic: GenericPackageDescription  #562 (line in Coconut source)
    ) -> GenericPackageDescription:  #563 (line in Coconut source)
    """
    transformAllBuildDepends :: (Dependency -> Dependency)
        -> GenericPackageDescription -> GenericPackageDescription
    """  #567 (line in Coconut source)
    return _coconut_tail_call_of(transformAllBuildDependsN)(  #568 (line in Coconut source)
        lambda dependencies: [func(dependency) for dependency in dependencies], generic)  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformAllBuildDepends)  #560 (line in Coconut source)


__all__ = [  #573 (line in Coconut source)
    "addBuildableCondition",  #574 (line in Coconut source)
    "extractConditions",  #575 (line in Coconut source)
    "finalizePD",  #576 (line in Coconut source)
    "flattenPackageDescription",  #577 (line in Coconut source)
    "freeVars",  #578 (line in Coconut source)
    "parseCondition",  #579 (line in Coconut source)
    "simplifyWithSysParams",  #580 (line in Coconut source)
    "transformAllBuildDepends",  #581 (line in Coconut source)
    "transformAllBuildDependsN",  #582 (line in Coconut source)
    "transformAllBuildInfos"]  #583 (line in Coconut source)
