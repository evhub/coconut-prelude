#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xde42bbb3

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/MissingDependency.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.MissingDependency: a dependency that isn't there.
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



from prelude.Distribution.Pretty import commaSpaceSep  #5 (line in Coconut source)
from prelude.Distribution.Pretty import pretty  #5 (line in Coconut source)
from prelude.Distribution.Types.Dependency import Dependency  #6 (line in Coconut source)
from prelude.Distribution.Types.Dependency import simplifyDependency  #6 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import prettyLibraryNames  #7 (line in Coconut source)
from prelude.Distribution.Types.MissingDependencyReason import MissingComponent  #8 (line in Coconut source)
from prelude.Distribution.Types.MissingDependencyReason import MissingDependencyReason  #8 (line in Coconut source)
from prelude.Distribution.Types.MissingDependencyReason import MissingLibrary  #8 (line in Coconut source)
from prelude.Distribution.Types.MissingDependencyReason import MissingPackage  #8 (line in Coconut source)
from prelude.Distribution.Types.MissingDependencyReason import WrongVersion  #8 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #15 (line in Coconut source)
from prelude.Text.PrettyPrint import empty  #15 (line in Coconut source)
from prelude.Text.PrettyPrint import _coconut_op_U3c_U2b_U3e  #15 (line in Coconut source)
from prelude.Text.PrettyPrint import parens  #15 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #15 (line in Coconut source)


if TYPE_CHECKING:  #18 (line in Coconut source)
    @_coconut_tco  #18 (line in Coconut source)
    def _shown(reason: MissingDependencyReason) -> Doc:  #18 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #18 (line in Coconut source)
            if _coconut.isinstance(reason, _coconut.unhandled_data_type(MissingLibrary, 1)[0] or MissingLibrary) or _coconut.isinstance(reason, _coconut.unhandled_data_type(MissingPackage, 0)[0] or MissingPackage) or _coconut.isinstance(reason, _coconut.unhandled_data_type(MissingComponent, 1)[0] or MissingComponent) or _coconut.isinstance(reason, _coconut.unhandled_data_type(WrongVersion, 1)[0] or WrongVersion):  #18 (line in Coconut source)
                pass  #18 (line in Coconut source)
            else:  #18 (line in Coconut source)
                _coconut.match_must_be_total(reason)  #18 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, MissingLibrary, 'MissingLibrary', 1)  # type: _coconut_matched_fields  #20 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, MissingPackage, 'MissingPackage', 0)  # type: _coconut_matched_fields  #21 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, MissingComponent, 'MissingComponent', 1)  # type: _coconut_matched_fields  #22 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, WrongVersion, 'WrongVersion', 1)  # type: _coconut_matched_fields  #23 (line in Coconut source)
        if _coconut.isinstance(reason, MissingLibrary):  #20 (line in Coconut source)
            names = _coconut.data_fields_tuple(_coconut.fields_of(MissingLibrary)(reason))[0]  #20 (line in Coconut source)
            return (_coconut_op_U3c_U2b_U3e)(text("missing"), prettyLibraryNames(empty, names))  #20 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(MissingPackage, _coconut.typing.cast(MissingPackage, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #21 (line in Coconut source)
        if _coconut.is_instance(reason, _coconut_case_instance_0):  #21 (line in Coconut source)
            return text("missing")  #21 (line in Coconut source)
        if _coconut.isinstance(reason, MissingComponent):  #22 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(MissingComponent)(reason))[0]  #22 (line in Coconut source)
            return (_coconut_op_U3c_U2b_U3e)(text("missing component"), pretty(name))  #22 (line in Coconut source)
        if _coconut.isinstance(reason, WrongVersion):  #23 (line in Coconut source)
            versions = _coconut.data_fields_tuple(_coconut.fields_of(WrongVersion)(reason))[0]  #23 (line in Coconut source)
            return (_coconut_op_U3c_U2b_U3e)(text("installed:"), commaSpaceSep(versions))  #23 (line in Coconut source)


        raise _coconut.NotImplementedError  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    @_coconut_tco  #18 (line in Coconut source)
    @_coconut_match_params('1 reason', {"reason": 'MissingDependencyReason', "return": 'Doc'})  #18 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #18 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #18 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #18 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #18 (line in Coconut source)
        if not _coconut_match_check_0:  #20 (line in Coconut source)
            if _coconut_match_args_len == 1:  #20 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #20 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, MissingLibrary if TYPE_CHECKING or _coconut_type(MissingLibrary) is _coconut_type else _coconut_checkable(MissingLibrary)):  #20 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, MissingLibrary, 'MissingLibrary', 1)  # type: _coconut_matched_fields  #20 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #20 (line in Coconut source)
                        _coconut_match_set_name_names = _coconut_match_temp_1[0]  #20 (line in Coconut source)
                        if not _coconut_match_kwargs:  #20 (line in Coconut source)
                            _coconut_match_check_0 = True  #20 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #20 (line in Coconut source)
                        _coconut_match_check_0 = None  #20 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, MissingLibrary, 'MissingLibrary', 1, ())  #20 (line in Coconut source)
            if _coconut_match_check_0:  #20 (line in Coconut source)
                names = _coconut_match_set_name_names  #20 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U2b_U3e))(text("missing"), prettyLibraryNames(empty, names))  #20 (line in Coconut source)

        if not _coconut_match_check_0:  #21 (line in Coconut source)
            if _coconut_match_args_len == 1:  #21 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #21 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, MissingPackage if TYPE_CHECKING or _coconut_type(MissingPackage) is _coconut_type else _coconut_checkable(MissingPackage)):  #21 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, MissingPackage, 'MissingPackage', 0)  # type: _coconut_matched_fields  #21 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #21 (line in Coconut source)
                        if not _coconut_match_kwargs:  #21 (line in Coconut source)
                            _coconut_match_check_0 = True  #21 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #21 (line in Coconut source)
                        _coconut_match_check_0 = None  #21 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, MissingPackage, 'MissingPackage', 0, ())  #21 (line in Coconut source)
            if _coconut_match_check_0:  #21 (line in Coconut source)

                return _coconut_tail_call_of(text)("missing")  #21 (line in Coconut source)

        if not _coconut_match_check_0:  #22 (line in Coconut source)
            if _coconut_match_args_len == 1:  #22 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #22 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, MissingComponent if TYPE_CHECKING or _coconut_type(MissingComponent) is _coconut_type else _coconut_checkable(MissingComponent)):  #22 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, MissingComponent, 'MissingComponent', 1)  # type: _coconut_matched_fields  #22 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #22 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #22 (line in Coconut source)
                        if not _coconut_match_kwargs:  #22 (line in Coconut source)
                            _coconut_match_check_0 = True  #22 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #22 (line in Coconut source)
                        _coconut_match_check_0 = None  #22 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, MissingComponent, 'MissingComponent', 1, ())  #22 (line in Coconut source)
            if _coconut_match_check_0:  #22 (line in Coconut source)
                name = _coconut_match_set_name_name  #22 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U2b_U3e))(text("missing component"), pretty(name))  #22 (line in Coconut source)

        if not _coconut_match_check_0:  #23 (line in Coconut source)
            if _coconut_match_args_len == 1:  #23 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #23 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, WrongVersion if TYPE_CHECKING or _coconut_type(WrongVersion) is _coconut_type else _coconut_checkable(WrongVersion)):  #23 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, WrongVersion, 'WrongVersion', 1)  # type: _coconut_matched_fields  #23 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #23 (line in Coconut source)
                        _coconut_match_set_name_versions = _coconut_match_temp_7[0]  #23 (line in Coconut source)
                        if not _coconut_match_kwargs:  #23 (line in Coconut source)
                            _coconut_match_check_0 = True  #23 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #23 (line in Coconut source)
                        _coconut_match_check_0 = None  #23 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, WrongVersion, 'WrongVersion', 1, ())  #23 (line in Coconut source)
            if _coconut_match_check_0:  #23 (line in Coconut source)
                versions = _coconut_match_set_name_versions  #23 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U2b_U3e))(text("installed:"), commaSpaceSep(versions))  #23 (line in Coconut source)



        if not _coconut_match_check_0:  #18 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #18 (line in Coconut source)




class MissingDependency(_coconut.NamedTuple("MissingDependency", [("dependency", 'Dependency'), ("reason", 'MissingDependencyReason')])):  #26 (line in Coconut source)
    """
    data MissingDependency = MissingDependency Dependency MissingDependencyReason
        deriving Show
    """  #30 (line in Coconut source)

    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('dependency', 'reason')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        dependency: Dependency  #26 (line in Coconut source)
        reason: MissingDependencyReason  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dependency, reason,) = _coconut.data_field_getters(2)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

    @_coconut_tco  #32 (line in Coconut source)
    def __pretty__(self) -> Doc:  #32 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3c_U2b_U3e))(pretty(simplifyDependency(self.dependency)), parens(_shown(self.reason)))  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dependency', 'reason'))  #33 (line in Coconut source)

__all__ = [  #36 (line in Coconut source)
    "MissingDependency",]  #37 (line in Coconut source)
