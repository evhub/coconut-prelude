#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdfe8ead6

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/MungedPackageName.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.MungedPackageName: names that sublibraries have where only
names of packages are allowed.

    prettyShow(MungedPackageName(PackageName("z-z"), LSubLibName(UnqualComponentName("a"))))
    # "z-z-z-z-a"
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



import re  #9 (line in Coconut source)
from itertools import groupby  #10 (line in Coconut source)

from prelude.Distribution.Parsec import ParsecParser  #12 (line in Coconut source)
from prelude.Distribution.Parsec import parsecUnqualComponentName  #12 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LMainLibName  #13 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LSubLibName  #13 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LibraryName  #13 (line in Coconut source)
from prelude.Distribution.Types.PackageName import PackageName  #14 (line in Coconut source)
from prelude.Distribution.Types.UnqualComponentName import UnqualComponentName  #15 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #16 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #16 (line in Coconut source)
from prelude.base.deriving import Ord  #17 (line in Coconut source)
from prelude.base.deriving import Read  #17 (line in Coconut source)
from prelude.base.deriving import deriving  #17 (line in Coconut source)


@deriving(Ord, Read)  #20 (line in Coconut source)
class MungedPackageName(_coconut.NamedTuple("MungedPackageName", [("package", 'PackageName'), ("library", 'LibraryName')])):  #21 (line in Coconut source)
    """
    data MungedPackageName = MungedPackageName PackageName LibraryName
        deriving (Eq, Ord, Show, Read)
    """  #25 (line in Coconut source)

    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('package', 'library')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        package: PackageName  #21 (line in Coconut source)
        library: LibraryName  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (package, library,) = _coconut.data_field_getters(2)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

    @_coconut_tco  #27 (line in Coconut source)
    def __pretty__(self) -> Doc:  #27 (line in Coconut source)
        return _coconut_tail_call_of(text)(encodeCompatPackageName(self).unPackageName)  #27 (line in Coconut source)


    @staticmethod  #29 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def __parsec__() -> ParsecParser[MungedPackageName]:  #30 (line in Coconut source)
        return _coconut_tail_call_of(parsecUnqualComponentName.__fmap__)(  #31 (line in Coconut source)
            lambda name: decodeCompatPackageName(PackageName(name)))  #32 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('package', 'library'))  #31 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def encodeCompatPackageName(name: MungedPackageName) -> PackageName:  #36 (line in Coconut source)
        """
    encodeCompatPackageName :: MungedPackageName -> PackageName
    """  #36 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #36 (line in Coconut source)
            if _coconut.isinstance(name, MungedPackageName):  #36 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = name[0]  #36 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = name[1]  #36 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(LMainLibName, 0)[0] or LMainLibName):  #36 (line in Coconut source)
                    pass  #36 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(LSubLibName, 1)[0] or LSubLibName):  #36 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #36 (line in Coconut source)
                    _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(LSubLibName)(_coconut_exhaustiveness_field_1))[0]  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(PackageName, 1)[0] or PackageName):  #36 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(UnqualComponentName, 1)[0] or UnqualComponentName):  #36 (line in Coconut source)
                            pass  #36 (line in Coconut source)
                        else:  #36 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #36 (line in Coconut source)
                    else:  #36 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #36 (line in Coconut source)
                else:  #36 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #36 (line in Coconut source)
            else:  #36 (line in Coconut source)
                _coconut.match_must_be_total(name)  #36 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, LMainLibName, 'LMainLibName', 0)  # type: _coconut_matched_fields  #43 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, PackageName, 'PackageName', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, LSubLibName, 'LSubLibName', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, UnqualComponentName, 'UnqualComponentName', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(LMainLibName, _coconut.typing.cast(LMainLibName, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #43 (line in Coconut source)
        if _coconut.isinstance(name, MungedPackageName) and _coconut.is_instance(name.library, _coconut_case_instance_0) and _coconut.bool():  #43 (line in Coconut source)
            _coconut_case_package_0 = name.package  #43 (line in Coconut source)
            return _coconut_case_package_0  #43 (line in Coconut source)
        if _coconut.isinstance(name, MungedPackageName) and _coconut.isinstance(name.package, PackageName) and _coconut.isinstance(name.library, LSubLibName) and _coconut.bool():  #45 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(LSubLibName)(name.library))[0]  #45 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, UnqualComponentName)  #45 (line in Coconut source)
            _coconut_case_package_1 = _coconut.data_fields_tuple(_coconut.fields_of(PackageName)(name.package))[0]  #45 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(UnqualComponentName)(_coconut_case_item_0))[0]  #45 (line in Coconut source)
            return (PackageName(f"z-{_encoded(_coconut_case_package_1)}-z-{_encoded(_coconut_case_name_0)}"))  #47 (line in Coconut source)


        raise _coconut.NotImplementedError  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'MungedPackageName', "return": 'PackageName'})  #36 (line in Coconut source)
    def encodeCompatPackageName(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)
        """
    encodeCompatPackageName :: MungedPackageName -> PackageName
    """  #36 (line in Coconut source)


        _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if not TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], MungedPackageName if TYPE_CHECKING or _coconut_type(MungedPackageName) is _coconut_type else _coconut_checkable(MungedPackageName))) if _coconut_match_args_len == 1 else False  #43 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #43 (line in Coconut source)
                if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #43 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, MungedPackageName if TYPE_CHECKING or _coconut_type(MungedPackageName) is _coconut_type else _coconut_checkable(MungedPackageName))):  #43 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, MungedPackageName, 'MungedPackageName', 2)  #43 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #43 (line in Coconut source)
                            _coconut_match_set_name_package = _coconut_match_temp_1[0]  #43 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[1]  #43 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, LMainLibName if TYPE_CHECKING or _coconut_type(LMainLibName) is _coconut_type else _coconut_checkable(LMainLibName)):  #43 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, LMainLibName, 'LMainLibName', 0)  # type: _coconut_matched_fields  #43 (line in Coconut source)
                                if _coconut_match_temp_3 is not None:  #43 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                        _coconut_match_check_0 = True  #43 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #43 (line in Coconut source)
                                    _coconut_match_check_0 = None  #43 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_2, LMainLibName, 'LMainLibName', 0, ())  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    package = _coconut_match_set_name_package  #43 (line in Coconut source)

                    return package  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #44 (line in Coconut source)
                if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #44 (line in Coconut source)
                    if (not TYPE_CHECKING or  #44 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_4, MungedPackageName if TYPE_CHECKING or  #45 (line in Coconut source)
                        _coconut_type(  #44 (line in Coconut source)
                        MungedPackageName) is _coconut_type else _coconut_checkable(MungedPackageName))):  #45 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, MungedPackageName, 'MungedPackageName', 2)  #44 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #44 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #44 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_temp_5[1]  #44 (line in Coconut source)
                            if (  #44 (line in Coconut source)
                                _coconut.isinstance(_coconut_match_temp_6, PackageName if TYPE_CHECKING or _coconut_type(PackageName) is _coconut_type else _coconut_checkable(PackageName))) and (_coconut.isinstance(_coconut_match_temp_7, LSubLibName if TYPE_CHECKING or _coconut_type(LSubLibName) is _coconut_type else _coconut_checkable(LSubLibName))):  #45 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, PackageName, 'PackageName', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, LSubLibName, 'LSubLibName', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                                if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #44 (line in Coconut source)
                                    _coconut_match_set_name_package = _coconut_match_temp_8[0]  #44 (line in Coconut source)
                                    _coconut_match_temp_10 = _coconut_match_temp_9[0]  #44 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_10, UnqualComponentName if TYPE_CHECKING or _coconut_type(UnqualComponentName) is _coconut_type else _coconut_checkable(UnqualComponentName)):  #44 (line in Coconut source)
                                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, UnqualComponentName, 'UnqualComponentName', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                                        if _coconut_match_temp_11 is not None:  #44 (line in Coconut source)
                                            _coconut_match_set_name_name = _coconut_match_temp_11[0]  #44 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                                _coconut_match_check_0 = True  #44 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #44 (line in Coconut source)
                                            _coconut_match_check_0 = None  #44 (line in Coconut source)
                                            _coconut_match_left_out_0 = (_coconut_match_temp_10, UnqualComponentName, 'UnqualComponentName', 1, ())  #44 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #44 (line in Coconut source)
                                    _coconut_match_check_0 = None  #44 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_6, PackageName, 'PackageName', 1, ())  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    package = _coconut_match_set_name_package  #44 (line in Coconut source)
                    name = _coconut_match_set_name_name  #44 (line in Coconut source)

                    return _coconut_tail_call_of(PackageName)(f"z-{_encoded(package)}-z-{_encoded(name)}")  #47 (line in Coconut source)



        if not _coconut_match_check_0:  #36 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def encodeCompatPackageName', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #36 (line in Coconut source)




@_coconut_tco  #51 (line in Coconut source)
def decodeCompatPackageName(name: PackageName) -> MungedPackageName:  #51 (line in Coconut source)
    """
    decodeCompatPackageName :: PackageName -> MungedPackageName
    """  #54 (line in Coconut source)
    _coconut_where_parts_0 = _decoded(name.unPackageName[2:])  #62 (line in Coconut source)


    if name.unPackageName.startswith("z-") and len(_coconut_where_parts_0) == 2:  #59 (line in Coconut source)
        return _coconut_tail_call_of(MungedPackageName)(  #56 (line in Coconut source)
                PackageName(_coconut_where_parts_0[0]), LSubLibName(UnqualComponentName(_coconut_where_parts_0[1])))  #57 (line in Coconut source)
    return _coconut_tail_call_of(MungedPackageName)(name, LMainLibName())  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeCompatPackageName)  #51 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _encoded(s: str) -> str:  #65 (line in Coconut source)
    # so that a z between two hyphens only ever separates the two names
    return _coconut_tail_call_of(re.sub)(r"(?<=-)(z+)(?=-)", r"z\1", s)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded)  #65 (line in Coconut source)


def _decoded(s: str) -> _coconut.typing.Sequence[str]:  #70 (line in Coconut source)
    return [  #71 (line in Coconut source)
        "-".join([re.sub(r"^z(z+)$", r"\1", word) for word in words])  #72 (line in Coconut source)
        for is_z, words in groupby(s.split("-"), (_coconut_complex_partial(_coconut.operator.eq, {1: "z"}, 2, ())))  #73 (line in Coconut source)
        if not is_z]  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #70 (line in Coconut source)


__all__ = [  #78 (line in Coconut source)
    "decodeCompatPackageName",  #79 (line in Coconut source)
    "encodeCompatPackageName",  #80 (line in Coconut source)
    "MungedPackageName"]  #81 (line in Coconut source)
