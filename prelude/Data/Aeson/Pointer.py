#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2caf2e0f

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Aeson/Pointer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Aeson.Pointer: JSON pointers (RFC 6901), the paths to values that Data.Aeson.Patch's
operations have (part of the aeson-diff package).

    parsePointer("/a~1b/0") == Right(Pointer([OKey("a/b"), AKey(0)]))
    pointer = Pointer([OKey("xs"), AKey(1)])
    formatPointer(pointer) == "/xs/1"
    get(pointer, toJSON({"xs": [3, 4]})) == Success(Number(4))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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

from prelude.base.deriving import deriving  #13 (line in Coconut source)
from prelude.base.deriving import Ord  #13 (line in Coconut source)
from prelude.base.deriving import Read  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.Data.Aeson import Array  #15 (line in Coconut source)
from prelude.Data.Aeson import encode  #15 (line in Coconut source)
from prelude.Data.Aeson import Error  #15 (line in Coconut source)
from prelude.Data.Aeson import modifyFailure  #15 (line in Coconut source)
from prelude.Data.Aeson import Number  #15 (line in Coconut source)
from prelude.Data.Aeson import Object  #15 (line in Coconut source)
from prelude.Data.Aeson import Result  #15 (line in Coconut source)
from prelude.Data.Aeson import String  #15 (line in Coconut source)
from prelude.Data.Aeson import Success  #15 (line in Coconut source)
from prelude.Data.Aeson import Value  #15 (line in Coconut source)


@deriving(Ord, Read)  #20 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Key'))  #21 (line in Coconut source)
class _coconut_union_Key(_coconut.union_base):  #21 (line in Coconut source)
    """
    data Key = OKey Key | AKey Int
    -- into an object, or into an array (or an object, whose key is a number's digits)
    """  #25 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OKey], _coconut.typing.Type[AKey]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Key]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('OKey', 'AKey')  #21 (line in Coconut source)

    @_coconut_tco  #30 (line in Coconut source)
    def __toJSON__(self: Key) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #30 (line in Coconut source)
        _coconut_case_match_to_0 = self  #30 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #31 (line in Coconut source)
        if TYPE_CHECKING:  #31 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #31 (line in Coconut source)
            _coconut_match_set_name_key = _coconut.unmatched  #31 (line in Coconut source)
            key = _coconut.unmatched  #31 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, OKey):  #31 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, OKey, 'OKey', 1)  #31 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #31 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_0[0]  #31 (line in Coconut source)
                _coconut_case_match_check_0 = True  #31 (line in Coconut source)
        if _coconut_case_match_check_0:  #31 (line in Coconut source)
            key = _coconut_match_set_name_key  #31 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #31 (line in Coconut source)
            return _coconut_tail_call_of(String)(key)  #31 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #32 (line in Coconut source)
            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #32 (line in Coconut source)
                _coconut_match_set_name_index = _coconut.unmatched  #32 (line in Coconut source)
                index = _coconut.unmatched  #32 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, AKey):  #32 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, AKey, 'AKey', 1)  #32 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #32 (line in Coconut source)
                    _coconut_match_set_name_index = _coconut_match_temp_1[0]  #32 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_case_match_check_0:  #32 (line in Coconut source)
                index = _coconut_match_set_name_index  #32 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #32 (line in Coconut source)
                return _coconut_tail_call_of(Number)(index)  #32 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #30 (line in Coconut source)
            if TYPE_CHECKING:  #30 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #30 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, OKey) or _coconut.isinstance(_coconut_case_match_to_0, AKey):  #30 (line in Coconut source)
                    _coconut.match_already_handled()  #30 (line in Coconut source)
                else:  #30 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #30 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #30 (line in Coconut source)

        raise _coconut_MatchError('def __toJSON__(self) -> Value = match self:', _coconut_case_match_to_0)  #30 (line in Coconut source)


    @staticmethod  #34 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, Key]:  #35 (line in Coconut source)
        _coconut_case_match_to_1 = v  #35 (line in Coconut source)
        if not TYPE_CHECKING:  #36 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_sentinel  #36 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #36 (line in Coconut source)
        if TYPE_CHECKING:  #36 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #36 (line in Coconut source)
            _coconut_match_set_name_key = _coconut.unmatched  #36 (line in Coconut source)
            key = _coconut.unmatched  #36 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #36 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, String, 'String', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #36 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_3[0]  #36 (line in Coconut source)
                _coconut_case_match_check_1 = True  #36 (line in Coconut source)
        if _coconut_case_match_check_1:  #36 (line in Coconut source)
            key = _coconut_match_set_name_key  #36 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #36 (line in Coconut source)
            return _coconut_tail_call_of(Right)(OKey(key))  #36 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #37 (line in Coconut source)
            if TYPE_CHECKING:  #37 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #37 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #37 (line in Coconut source)
                n = _coconut.unmatched  #37 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Number if TYPE_CHECKING or _coconut_type(Number) is _coconut_type else _coconut_checkable(Number)):  #37 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Number, 'Number', 1)  # type: _coconut_matched_fields  #37 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #37 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_2[0]  #37 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #37 (line in Coconut source)
            if _coconut_case_match_check_1:  #37 (line in Coconut source)
                n = _coconut_match_set_name_n  #37 (line in Coconut source)
            if _coconut_case_match_check_1 and not (n == int(n)):  #37 (line in Coconut source)
                _coconut_case_match_check_1 = False  #37 (line in Coconut source)

            if _coconut_case_match_check_1 is True:  #37 (line in Coconut source)
                if TYPE_CHECKING:  #37 (line in Coconut source)
                    assert n == int(n)  #37 (line in Coconut source)
                return _coconut_tail_call_of(Right)(AKey(int(n)))  #37 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #38 (line in Coconut source)
            if (not TYPE_CHECKING and _coconut_match_temp_2 is _coconut_case_match_to_1 or _coconut.isinstance(_coconut_case_match_to_1, Number if TYPE_CHECKING or _coconut_type(Number) is _coconut_type else _coconut_checkable(Number))):  #38 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Number, 'Number', 1) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #38 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #38 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #38 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #38 (line in Coconut source)
                return _coconut_tail_call_of(Left)("A numeric key must be a positive whole number.")  #38 (line in Coconut source)
        return _coconut_tail_call_of(Left)("A key element must be a number or a string.")  #39 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #21 (line in Coconut source)
class OKey(_coconut_union_Key, _coconut.NamedTuple("OKey", [("key", 'str')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('key',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        key: str  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #26 (line in Coconut source)
class AKey(_coconut_union_Key, _coconut.NamedTuple("AKey", [("index", 'int')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('index',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        index: int  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #27 (line in Coconut source)

if TYPE_CHECKING:  #21 (line in Coconut source)
    Key: _coconut.typing.TypeAlias = OKey | AKey  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_Key.__union_variants__ = (OKey, AKey)  #21 (line in Coconut source)
    _coconut_union_Key.__union__ = _coconut_union_Key  #21 (line in Coconut source)
    Key = _coconut_union_Key  #21 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    Path = _coconut.TypeAliasType("Path", 'T.List[Key]')  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    Path = _coconut_type_alias('Path', 'T.List[Key]', _coconut.globals())  #42 (line in Coconut source)



@deriving(Ord, Read)  #45 (line in Coconut source)
class Pointer(_coconut.NamedTuple("Pointer", [("pointerPath", 'Path')])):  #46 (line in Coconut source)
    """
    newtype Pointer = Pointer {pointerPath :: Path}
    """  #49 (line in Coconut source)

    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('pointerPath',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        pointerPath: Path  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pointerPath,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

    @_coconut_tco  #51 (line in Coconut source)
    def __mappend__(self, other: Pointer) -> Pointer:  #51 (line in Coconut source)
        return _coconut_tail_call_of(Pointer)([*self.pointerPath, *other.pointerPath])  #52 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def __mempty__() -> Pointer:  #55 (line in Coconut source)
        return _coconut_tail_call_of(Pointer)([])  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __toJSON__(self) -> Value:  #57 (line in Coconut source)
        return _coconut_tail_call_of(String)(formatPointer(self))  #57 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, Pointer]:  #60 (line in Coconut source)
        return _coconut_tail_call_of(modifyFailure)(  #61 (line in Coconut source)
            (_coconut_left_section(_coconut.operator.add, "Could not parse JSON pointer: ")),  #62 (line in Coconut source)
            parsePointer(v.text) if (isinstance)(v, String) else (  #63 (line in Coconut source)
                Left("A JSON pointer must be a string.")))  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pointerPath',))  #61 (line in Coconut source)

def toAesonKey(key: Key) -> str:  #69 (line in Coconut source)
    """
    toAesonKey :: Key -> Key
    """  #72 (line in Coconut source)
    return key.key if (_coconut.isinstance)(key, OKey) else str(key.index)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAesonKey)  #69 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def _format_key(key: Key) -> str:  #76 (line in Coconut source)
    return _coconut_tail_call_of(toAesonKey(key).replace("~", "~0").replace)("/", "~1")  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_key)  #76 (line in Coconut source)


def formatPointer(pointer: Pointer) -> str:  #79 (line in Coconut source)
    """
    formatPointer :: Pointer -> Text
    """  #82 (line in Coconut source)
    return "".join(["/" + _format_key(key) for key in pointer.pointerPath])  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatPointer)  #79 (line in Coconut source)


def _parse_key(text: str) -> Key:  #86 (line in Coconut source)
    # (an index is written without leading zeros, so "07" can only be an object's key)
    return AKey(int(text)) if text.isdecimal() and str(int(text)) == text else (  #88 (line in Coconut source)
        OKey(text.replace("~1", "/").replace("~0", "~")))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_key)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def parsePointer(text: str) -> Either[str, Pointer]:  #93 (line in Coconut source)
    """
    parsePointer :: Text -> Parser Pointer
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(Right)(Pointer([_parse_key(part) for part in text.split("/")[1:]]))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsePointer)  #93 (line in Coconut source)


if TYPE_CHECKING:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def get(pointer: Pointer, value: Value) -> Result[Value]:  #100 (line in Coconut source)
        """
    get :: Pointer -> Value -> Result Value
    """  #100 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        if _coconut.isinstance(pointer, Pointer) and _coconut.isinstance(pointer.pointerPath, _coconut.abc.Sequence) and not _coconut.isinstance(pointer.pointerPath, (_coconut.str, _coconut.bytes)) and _coconut.len(pointer.pointerPath) == 0 and _coconut.bool():  #105 (line in Coconut source)
            return Success(value)  #105 (line in Coconut source)
        if _coconut.isinstance(pointer, Pointer) and _coconut.isinstance(pointer.pointerPath, _coconut.abc.Sequence) and not _coconut.isinstance(pointer.pointerPath, (_coconut.str, _coconut.bytes)) and _coconut.len(pointer.pointerPath) >= 1 and _coconut.isinstance(value, Array) and _coconut.bool():  #106 (line in Coconut source)
            _coconut_case_item_0 = pointer.pointerPath[0]  # pyright: ignore[reportGeneralTypeIssues]  #106 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, AKey)  #106 (line in Coconut source)
            i = _coconut_case_item_0.index  #106 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(pointer.pointerPath)[1:]  #106 (line in Coconut source)
            elems = _coconut.data_fields_tuple(_coconut.fields_of(Array)(value))[0]  #106 (line in Coconut source)
            return get(Pointer(_coconut_case_rest_0), elems[i]) if i < len(elems) else Error("")  #107 (line in Coconut source)
        if _coconut.isinstance(pointer, Pointer) and _coconut.isinstance(pointer.pointerPath, _coconut.abc.Sequence) and not _coconut.isinstance(pointer.pointerPath, (_coconut.str, _coconut.bytes)) and _coconut.len(pointer.pointerPath) >= 1 and _coconut.isinstance(value, Object) and _coconut.bool():  #108 (line in Coconut source)
            key = _coconut_sentinel  #108 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(pointer.pointerPath)[1:]  #108 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(Object)(value))[0]  #108 (line in Coconut source)
            name = toAesonKey(key)  #109 (line in Coconut source)
            return get(Pointer(_coconut_case_rest_1), items[name]) if name in items else Error("")  #110 (line in Coconut source)
        _coconut_case_pointer_0 = _coconut_case_value_0 = _coconut_sentinel  #111 (line in Coconut source)
        return pointerFailure(_coconut_case_pointer_0, _coconut_case_value_0)  #111 (line in Coconut source)


else:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    @_coconut_match_params('0 pointer, value', {"pointer": 'Pointer', "value": 'Value', "return": 'Result[Value]'})  #100 (line in Coconut source)
    def get(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)
        """
    get :: Pointer -> Value -> Result Value
    """  #100 (line in Coconut source)
        while True:  #100 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #100 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #100 (line in Coconut source)
            if not _coconut_match_check_0:  #105 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #105 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #105 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Pointer if TYPE_CHECKING or _coconut_type(Pointer) is _coconut_type else _coconut_checkable(Pointer)):  #105 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_5, Pointer, 'Pointer', 1)  #105 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_6  #105 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #105 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[0]  #105 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 0):  #105 (line in Coconut source)
                                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                                    _coconut_match_check_0 = True  #105 (line in Coconut source)
                if _coconut_match_check_0:  #105 (line in Coconut source)
                    value = _coconut_match_set_name_value  #105 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #105 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Pointer([]), value)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #105 (line in Coconut source)

                    return _coconut_tail_call_of(Success)(value)  #105 (line in Coconut source)

            if not _coconut_match_check_0:  #106 (line in Coconut source)
                if not TYPE_CHECKING:  #106 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Pointer if TYPE_CHECKING or _coconut_type(Pointer) is _coconut_type else _coconut_checkable(Pointer))) if _coconut_match_args_len == 2 else False  #106 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #106 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #106 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[0]  #106 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[1]  #106 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, Pointer if TYPE_CHECKING or _coconut_type(Pointer) is _coconut_type else _coconut_checkable(Pointer)))) and (_coconut.isinstance(_coconut_match_temp_10, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array))):  #106 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_9, Pointer, 'Pointer', 1)  #106 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Array, 'Array', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                            if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_12 is not None):  #106 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_temp_11[0]  #106 (line in Coconut source)
                                _coconut_match_set_name_elems = _coconut_match_temp_12[0]  #106 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) >= 1):  #106 (line in Coconut source)
                                    _coconut_match_temp_14 = _coconut_match_temp_13[0]  #106 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_14, AKey):  #106 (line in Coconut source)
                                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, AKey, 'AKey', 1)  #106 (line in Coconut source)
                                        _coconut_match_temp_16 = _coconut.list(_coconut_match_temp_13)[1:]  #106 (line in Coconut source)
                                        if _coconut_match_temp_15 is not None:  #106 (line in Coconut source)
                                            _coconut_match_set_name_i = _coconut_match_temp_15[0]  #106 (line in Coconut source)
                                            _coconut_match_set_name_rest = _coconut_match_temp_16  #106 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                                _coconut_match_check_0 = True  #106 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #106 (line in Coconut source)
                                _coconut_match_check_0 = None  #106 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_10, Array, 'Array', 1, ())  #106 (line in Coconut source)
                    if _coconut_match_check_0:  #106 (line in Coconut source)
                        i = _coconut_match_set_name_i  #106 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #106 (line in Coconut source)
                        elems = _coconut_match_set_name_elems  #106 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #106 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Pointer([AKey(i)] + rest), Array(elems))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)

                        if i < len(elems):  #107 (line in Coconut source)
                            try:  #107 (line in Coconut source)
                                _coconut_tre_check_0 = get is _coconut_recursive_func_0  #107 (line in Coconut source)
                            except _coconut.NameError:  #107 (line in Coconut source)
                                _coconut_tre_check_0 = False  #107 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #107 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = (Pointer(rest), elems[i],), {}  #107 (line in Coconut source)
                                continue  #107 (line in Coconut source)
                            else:  #107 (line in Coconut source)
                                return _coconut_tail_call_of(get)(Pointer(rest), elems[i])  #107 (line in Coconut source)
                        return _coconut_tail_call_of(Error)("")  #107 (line in Coconut source)

            if not _coconut_match_check_0:  #108 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #108 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #108 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[0]  #108 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[1]  #108 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_17, Pointer if TYPE_CHECKING or _coconut_type(Pointer) is _coconut_type else _coconut_checkable(Pointer)))) and (_coconut.isinstance(_coconut_match_temp_18, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object))):  #108 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_17, Pointer, 'Pointer', 1)  #108 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Object, 'Object', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                            if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #108 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_temp_19[0]  #108 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_20[0]  #108 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) >= 1):  #108 (line in Coconut source)
                                    _coconut_match_set_name_key = _coconut_match_temp_21[0]  #108 (line in Coconut source)
                                    _coconut_match_temp_22 = _coconut.list(_coconut_match_temp_21)[1:]  #108 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_22  #108 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                        _coconut_match_check_0 = True  #108 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #108 (line in Coconut source)
                                _coconut_match_check_0 = None  #108 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_18, Object, 'Object', 1, ())  #108 (line in Coconut source)
                    if _coconut_match_check_0:  #108 (line in Coconut source)
                        key = _coconut_match_set_name_key  #108 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #108 (line in Coconut source)
                        items = _coconut_match_set_name_items  #108 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #108 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Pointer([key] + rest), Object(items))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)

                        name = toAesonKey(key)  #109 (line in Coconut source)
                        if name in items:  #110 (line in Coconut source)
                            try:  #110 (line in Coconut source)
                                _coconut_tre_check_0 = get is _coconut_recursive_func_0  #110 (line in Coconut source)
                            except _coconut.NameError:  #110 (line in Coconut source)
                                _coconut_tre_check_0 = False  #110 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #110 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = (Pointer(rest), items[name],), {}  #110 (line in Coconut source)
                                continue  #110 (line in Coconut source)
                            else:  #110 (line in Coconut source)
                                return _coconut_tail_call_of(get)(Pointer(rest), items[name])  #110 (line in Coconut source)
                        return _coconut_tail_call_of(Error)("")  #110 (line in Coconut source)

            if not _coconut_match_check_0:  #111 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pointer" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pointer")  #111 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #111 (line in Coconut source)
                    _coconut_match_set_name_pointer = _coconut_match_temp_23  #111 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_24  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_0 = True  #111 (line in Coconut source)
                if _coconut_match_check_0:  #111 (line in Coconut source)
                    pointer = _coconut_match_set_name_pointer  #111 (line in Coconut source)
                    value = _coconut_match_set_name_value  #111 (line in Coconut source)

                    return _coconut_tail_call_of(pointerFailure)(pointer, value)  #111 (line in Coconut source)



            if not _coconut_match_check_0:  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def get', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #100 (line in Coconut source)
            return None  #100 (line in Coconut source)

    _coconut_recursive_func_0 = get  #100 (line in Coconut source)



@_coconut_tco  #114 (line in Coconut source)
def pointerFailure(pointer: Pointer, value: Value) -> Result[T.Any]:  #114 (line in Coconut source)
    """
    pointerFailure :: Pointer -> Value -> Result a
    -- an Error, about a pointer whose first key isn't one of the value's
    """  #118 (line in Coconut source)
    path = pointer.pointerPath  #119 (line in Coconut source)
    if not path:  #120 (line in Coconut source)
        return _coconut_tail_call_of(Error)("Cannot follow empty pointer. This is impossible.")  #121 (line in Coconut source)
    expected = "array" if (_coconut.isinstance)(path[0], AKey) else "object"  #122 (line in Coconut source)
    return _coconut_tail_call_of(Error)(  #123 (line in Coconut source)
        f"Cannot follow pointer {encode(path).decode('utf-8')}. "  #124 (line in Coconut source)
        + f"Expected {expected} but got {encode(value).decode('utf-8')}")  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointerFailure)  #114 (line in Coconut source)


__all__ = [  #129 (line in Coconut source)
    "Pointer",  #130 (line in Coconut source)
    "Key",  #131 (line in Coconut source)
    "OKey",  #132 (line in Coconut source)
    "AKey",  #133 (line in Coconut source)
    "Path",  #134 (line in Coconut source)
    "formatPointer",  #135 (line in Coconut source)
    "parsePointer",  #136 (line in Coconut source)
    "toAesonKey",  #137 (line in Coconut source)
    "get", "pointerFailure"]  #138 (line in Coconut source)
