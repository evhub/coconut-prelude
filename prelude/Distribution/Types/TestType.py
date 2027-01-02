#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd368c997

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/TestType.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.TestType: how a test suite is run.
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



from prelude.Distribution.Parsec import ParsecParser  #5 (line in Coconut source)
from prelude.Distribution.Parsec import parsecStandard  #5 (line in Coconut source)
from prelude.Distribution.Pretty import pretty  #6 (line in Coconut source)
from prelude.Distribution.Types.Version import Version  #7 (line in Coconut source)
from prelude.Distribution.Types.Version import mkVersion  #7 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #8 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #8 (line in Coconut source)
from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.deriving import Read  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #10 (line in Coconut source)


@deriving(Ord, Read)  #13 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('TestType'))  #14 (line in Coconut source)
class _coconut_union_TestType(_coconut.union_base):  #14 (line in Coconut source)
    """
    data TestType = TestTypeExe Version | TestTypeLib Version
        | TestTypeUnknown String Version
        deriving (Eq, Ord, Show, Read)
    """  #19 (line in Coconut source)

    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TestTypeExe], _coconut.typing.Type[TestTypeLib], _coconut.typing.Type[TestTypeUnknown]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TestType]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('TestTypeExe', 'TestTypeLib', 'TestTypeUnknown')  #14 (line in Coconut source)

    if TYPE_CHECKING:  #26 (line in Coconut source)
        @_coconut_tco  #26 (line in Coconut source)
        def __pretty__(self: TestType) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #26 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #26 (line in Coconut source)
                if _coconut.isinstance(self, TestTypeExe) or _coconut.isinstance(self, TestTypeLib) or _coconut.isinstance(self, TestTypeUnknown):  #26 (line in Coconut source)
                    pass  #26 (line in Coconut source)
                else:  #26 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #26 (line in Coconut source)
            if _coconut.isinstance(self, TestTypeExe):  #28 (line in Coconut source)
                _coconut_case_version_0 = self.version  #28 (line in Coconut source)
                return (_coconut_op_U3c_U3e)(text("exitcode-stdio-"), pretty(_coconut_case_version_0))  #28 (line in Coconut source)
            if _coconut.isinstance(self, TestTypeLib):  #29 (line in Coconut source)
                _coconut_case_version_1 = self.version  #29 (line in Coconut source)
                return (_coconut_op_U3c_U3e)(text("detailed-"), pretty(_coconut_case_version_1))  #29 (line in Coconut source)
            if _coconut.isinstance(self, TestTypeUnknown):  #30 (line in Coconut source)
                name = self.name  #30 (line in Coconut source)
                _coconut_case_version_2 = self.version  #30 (line in Coconut source)
                return (_coconut_op_U3c_U3e)(text(f"{name}-"), pretty(_coconut_case_version_2))  #30 (line in Coconut source)

            raise _coconut.NotImplementedError  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        @_coconut_tco  #26 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Doc'}, classdict=_coconut.locals())  #26 (line in Coconut source)
        def __pretty__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #26 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #26 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #26 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #26 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #26 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #26 (line in Coconut source)
            if not _coconut_match_check_0:  #28 (line in Coconut source)
                if _coconut_match_args_len == 1:  #28 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #28 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, TestTypeExe):  #28 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, TestTypeExe, 'TestTypeExe', 1)  #28 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #28 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_1[0]  #28 (line in Coconut source)
                            if not _coconut_match_kwargs:  #28 (line in Coconut source)
                                _coconut_match_check_0 = True  #28 (line in Coconut source)
                if _coconut_match_check_0:  #28 (line in Coconut source)
                    version = _coconut_match_set_name_version  #28 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text("exitcode-stdio-"), pretty(version))  #28 (line in Coconut source)

            if not _coconut_match_check_0:  #29 (line in Coconut source)
                if _coconut_match_args_len == 1:  #29 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #29 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, TestTypeLib):  #29 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, TestTypeLib, 'TestTypeLib', 1)  #29 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #29 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_3[0]  #29 (line in Coconut source)
                            if not _coconut_match_kwargs:  #29 (line in Coconut source)
                                _coconut_match_check_0 = True  #29 (line in Coconut source)
                if _coconut_match_check_0:  #29 (line in Coconut source)
                    version = _coconut_match_set_name_version  #29 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text("detailed-"), pretty(version))  #29 (line in Coconut source)

            if not _coconut_match_check_0:  #30 (line in Coconut source)
                if _coconut_match_args_len == 1:  #30 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #30 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, TestTypeUnknown):  #30 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, TestTypeUnknown, 'TestTypeUnknown', 2)  #30 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #30 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_5[0]  #30 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_5[1]  #30 (line in Coconut source)
                            if not _coconut_match_kwargs:  #30 (line in Coconut source)
                                _coconut_match_check_0 = True  #30 (line in Coconut source)
                if _coconut_match_check_0:  #30 (line in Coconut source)
                    name = _coconut_match_set_name_name  #30 (line in Coconut source)
                    version = _coconut_match_set_name_version  #30 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text(f"{name}-"), pretty(version))  #30 (line in Coconut source)


            if _coconut_match_check_0 is False:  #26 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pretty__', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)




    @staticmethod  #32 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    def __parsec__() -> ParsecParser[TestType]:  #33 (line in Coconut source)
        return _coconut_tail_call_of(parsecStandard)(Version, _named)  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #14 (line in Coconut source)
class TestTypeExe(_coconut_union_TestType, _coconut.NamedTuple("TestTypeExe", [("version", 'Version')]), _coconut.union_variant):  # exitcode-stdio-x.y  #21 (line in Coconut source)
    __slots__ = ()  # exitcode-stdio-x.y  #21 (line in Coconut source)
    _coconut_is_data = True  # exitcode-stdio-x.y  #21 (line in Coconut source)
    __match_args__ = ('version',)  # exitcode-stdio-x.y  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # exitcode-stdio-x.y  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # exitcode-stdio-x.y  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # exitcode-stdio-x.y  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # exitcode-stdio-x.y  #21 (line in Coconut source)
    def __eq__(self, other):  # exitcode-stdio-x.y  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # exitcode-stdio-x.y  #21 (line in Coconut source)
    def __hash__(self):  # exitcode-stdio-x.y  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # exitcode-stdio-x.y  #21 (line in Coconut source)
    if not TYPE_CHECKING:  # exitcode-stdio-x.y  #21 (line in Coconut source)
        version: Version  # exitcode-stdio-x.y  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # exitcode-stdio-x.y  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # exitcode-stdio-x.y  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # exitcode-stdio-x.y  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # exitcode-stdio-x.y  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # exitcode-stdio-x.y  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  # exitcode-stdio-x.y  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # exitcode-stdio-x.y  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  # exitcode-stdio-x.y  #21 (line in Coconut source)
class TestTypeLib(_coconut_union_TestType, _coconut.NamedTuple("TestTypeLib", [("version", 'Version')]), _coconut.union_variant):  # detailed-x.y  #22 (line in Coconut source)
    __slots__ = ()  # detailed-x.y  #22 (line in Coconut source)
    _coconut_is_data = True  # detailed-x.y  #22 (line in Coconut source)
    __match_args__ = ('version',)  # detailed-x.y  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # detailed-x.y  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # detailed-x.y  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # detailed-x.y  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # detailed-x.y  #22 (line in Coconut source)
    def __eq__(self, other):  # detailed-x.y  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # detailed-x.y  #22 (line in Coconut source)
    def __hash__(self):  # detailed-x.y  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # detailed-x.y  #22 (line in Coconut source)
    if not TYPE_CHECKING:  # detailed-x.y  #22 (line in Coconut source)
        version: Version  # detailed-x.y  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # detailed-x.y  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # detailed-x.y  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # detailed-x.y  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # detailed-x.y  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # detailed-x.y  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  # detailed-x.y  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # detailed-x.y  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  # detailed-x.y  #22 (line in Coconut source)
class TestTypeUnknown(_coconut_union_TestType, _coconut.NamedTuple("TestTypeUnknown", [("name", 'str'), ("version", 'Version')]), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('name', 'version')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        name: str  #23 (line in Coconut source)
        version: Version  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, version,) = _coconut.data_field_getters(2)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'version'))  #23 (line in Coconut source)

if TYPE_CHECKING:  #14 (line in Coconut source)
    TestType: _coconut.typing.TypeAlias = TestTypeExe | TestTypeLib | TestTypeUnknown  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_TestType.__union_variants__ = (TestTypeExe, TestTypeLib, TestTypeUnknown)  #14 (line in Coconut source)
    _coconut_union_TestType.__union__ = _coconut_union_TestType  #14 (line in Coconut source)
    TestType = _coconut_union_TestType  #14 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    def _named(version: Version, name: str) -> TestType:  #36 (line in Coconut source)

        if name == "exitcode-stdio":  #38 (line in Coconut source)
            return TestTypeExe(version)  #38 (line in Coconut source)
        if name == "detailed":  #39 (line in Coconut source)
            return TestTypeLib(version)  #39 (line in Coconut source)
        return TestTypeUnknown(name, version)  #40 (line in Coconut source)


#: testTypeExe :: TestType
else:  #36 (line in Coconut source)
    @_coconut_match_params('0 version, name', {"version": 'Version', "name": 'str', "return": 'TestType'})  #36 (line in Coconut source)
    def _named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #36 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
        if not _coconut_match_check_1:  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("version" not in _coconut_match_kwargs):  #38 (line in Coconut source)
                if _coconut_match_args[1] == "exitcode-stdio":  #38 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_args[0]  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_1 = True  #38 (line in Coconut source)
            if _coconut_match_check_1:  #38 (line in Coconut source)
                version = _coconut_match_set_name_version  #38 (line in Coconut source)

                return TestTypeExe(version)  #38 (line in Coconut source)

        if not _coconut_match_check_1:  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("version" not in _coconut_match_kwargs):  #39 (line in Coconut source)
                if _coconut_match_args[1] == "detailed":  #39 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_args[0]  #39 (line in Coconut source)
                    if not _coconut_match_kwargs:  #39 (line in Coconut source)
                        _coconut_match_check_1 = True  #39 (line in Coconut source)
            if _coconut_match_check_1:  #39 (line in Coconut source)
                version = _coconut_match_set_name_version  #39 (line in Coconut source)

                return TestTypeLib(version)  #39 (line in Coconut source)

        if not _coconut_match_check_1:  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("version" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("version")  #40 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #40 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_temp_6  #40 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_7  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_1 = True  #40 (line in Coconut source)
            if _coconut_match_check_1:  #40 (line in Coconut source)
                version = _coconut_match_set_name_version  #40 (line in Coconut source)
                name = _coconut_match_set_name_name  #40 (line in Coconut source)

                return TestTypeUnknown(name, version)  #40 (line in Coconut source)




        if _coconut_match_check_1 is False:  #36 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




testTypeExe: TestType = TestTypeExe(mkVersion([1, 0]))  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)

#: testTypeLib :: TestType
testTypeLib: TestType = TestTypeLib(mkVersion([0, 9]))  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)

#: knownTestTypes :: [TestType]
knownTestTypes: _coconut.typing.Sequence[TestType] = [testTypeExe, testTypeLib]  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)


__all__ = [  #53 (line in Coconut source)
    "knownTestTypes",  #54 (line in Coconut source)
    "TestType",  #55 (line in Coconut source)
    "TestTypeExe",  #56 (line in Coconut source)
    "testTypeExe",  #57 (line in Coconut source)
    "TestTypeLib",  #58 (line in Coconut source)
    "testTypeLib",  #59 (line in Coconut source)
    "TestTypeUnknown"]  #60 (line in Coconut source)
