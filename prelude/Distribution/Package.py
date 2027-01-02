#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf9b461a6

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Distribution/Package.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Package: packages, by their names and versions.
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

from prelude.Distribution.Types import ComponentId as _ComponentId  #7 (line in Coconut source)
from prelude.Distribution.Types import Dependency as _Dependency  #8 (line in Coconut source)
from prelude.Distribution.Types import PackageId as _PackageId  #9 (line in Coconut source)
from prelude.Distribution.Types import PackageName as _PackageName  #10 (line in Coconut source)
from prelude.Distribution.Types import PkgconfigName as _PkgconfigName  #11 (line in Coconut source)
from prelude.Distribution.Types import UnitId as _UnitId  #12 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.ComponentId")  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Distribution.Types.ComponentId import *  # NOQA (re-exported)  #13 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #13 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.Dependency")  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Distribution.Types.Dependency import *  # NOQA (re-exported)  #14 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Distribution.Types.GenericPackageDescription import GenericPackageDescription  #15 (line in Coconut source)
from prelude.Distribution.Types.PackageDescription import PackageDescription  #18 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.PackageId")  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Distribution.Types.PackageId import *  # NOQA (re-exported)  #19 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Distribution.Types.PackageId import PackageIdentifier  #20 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.PackageName")  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Distribution.Types.PackageName import *  # NOQA (re-exported)  #21 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Distribution.Types.PackageName import PackageName  #22 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.PkgconfigName")  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Distribution.Types.PkgconfigName import *  # NOQA (re-exported)  #23 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (re-exported)  #23 (line in Coconut source)
_coconut_star_import_5 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.Types.UnitId")  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Distribution.Types.UnitId import *  # NOQA (re-exported)  #24 (line in Coconut source)
_coconut_star_import_5.finish()  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Distribution.Types.Version import Version  #25 (line in Coconut source)
from prelude.base.instances import method  #26 (line in Coconut source)


if TYPE_CHECKING:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def packageId(package: T.Any) -> PackageIdentifier:  #29 (line in Coconut source)
        """
    class Package pkg where packageId :: pkg -> PackageIdentifier
    -- of a description, or anything with a __packageId__
    """  #29 (line in Coconut source)


        _coconut_case_instance_0 = _coconut.instance_of(PackageIdentifier, _coconut.typing.cast(PackageIdentifier, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #37 (line in Coconut source)
        if _coconut.is_instance(package, _coconut_case_instance_0):  #37 (line in Coconut source)
            _coconut_case_package_0 = package  #37 (line in Coconut source)
            return _coconut_case_package_0  #37 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(PackageDescription, _coconut.typing.cast(PackageDescription, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #38 (line in Coconut source)
        if _coconut.is_instance(package, _coconut_case_instance_1):  #38 (line in Coconut source)
            _coconut_case_package_1 = package  #38 (line in Coconut source)
            return _coconut_case_package_1.package  #38 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(GenericPackageDescription, _coconut.typing.cast(GenericPackageDescription, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
        if _coconut.is_instance(package, _coconut_case_instance_2):  #40 (line in Coconut source)
            _coconut_case_package_2 = package  #40 (line in Coconut source)
            return (_coconut_case_package_2.packageDescription.package)  #40 (line in Coconut source)
        return method(package, "__packageId__")()  #42 (line in Coconut source)


else:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    @_coconut_match_params('0 package', {"package": 'T.Any', "return": 'PackageIdentifier'})  #29 (line in Coconut source)
    def packageId(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)
        """
    class Package pkg where packageId :: pkg -> PackageIdentifier
    -- of a description, or anything with a __packageId__
    """  #29 (line in Coconut source)


        _coconut_match_check_0 = False  # type: _coconut.bool  #29 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #29 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #29 (line in Coconut source)
        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("package" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("package")  #37 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, PackageIdentifier):  #37 (line in Coconut source)
                    _coconut_match_set_name_package = _coconut_match_temp_0  #37 (line in Coconut source)
                    if not _coconut_match_kwargs:  #37 (line in Coconut source)
                        _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                package = _coconut_match_set_name_package  #37 (line in Coconut source)

                return package  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("package" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("package")  #38 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, PackageDescription):  #38 (line in Coconut source)
                    _coconut_match_set_name_package = _coconut_match_temp_1  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                package = _coconut_match_set_name_package  #38 (line in Coconut source)

                return package.package  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("package" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("package")  #39 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, GenericPackageDescription):  #39 (line in Coconut source)
                    _coconut_match_set_name_package = _coconut_match_temp_2  #39 (line in Coconut source)
                    if not _coconut_match_kwargs:  #39 (line in Coconut source)
                        _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                package = _coconut_match_set_name_package  #39 (line in Coconut source)

                return (package.packageDescription.package)  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("package" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("package")  #42 (line in Coconut source)
                _coconut_match_set_name_package = _coconut_match_temp_3  #42 (line in Coconut source)
                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                    _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                package = _coconut_match_set_name_package  #42 (line in Coconut source)

                return _coconut_tail_call_of(method(package, "__packageId__"))()  #42 (line in Coconut source)



        if _coconut_match_check_0 is False:  #29 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def packageId', _coconut_match_args, _coconut_match_kwargs)  #29 (line in Coconut source)




def packageName(package: T.Any) -> PackageName:  #45 (line in Coconut source)
    """
    packageName :: Package pkg => pkg -> PackageName
    """  #48 (line in Coconut source)
    return packageId(package).pkgName  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packageName)  #45 (line in Coconut source)


def packageVersion(package: T.Any) -> Version:  #52 (line in Coconut source)
    """
    packageVersion :: Package pkg => pkg -> Version
    """  #55 (line in Coconut source)
    return packageId(package).pkgVersion  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packageVersion)  #52 (line in Coconut source)


__all__ = ["packageId", "packageName", "packageVersion"]  #59 (line in Coconut source)
__all__.extend(_ComponentId.__all__)  # NOQA (re-exported; pyright reads this form)  #60 (line in Coconut source)
__all__.extend(_Dependency.__all__)  # NOQA (re-exported; pyright reads this form)  #61 (line in Coconut source)
__all__.extend(_PackageId.__all__)  # NOQA (re-exported; pyright reads this form)  #62 (line in Coconut source)
__all__.extend(_PackageName.__all__)  # NOQA (re-exported; pyright reads this form)  #63 (line in Coconut source)
__all__.extend(_PkgconfigName.__all__)  # NOQA (re-exported; pyright reads this form)  #64 (line in Coconut source)
__all__.extend(_UnitId.__all__)  # NOQA (re-exported; pyright reads this form)  #65 (line in Coconut source)
