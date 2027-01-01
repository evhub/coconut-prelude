#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x846b8fe4

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/Text/Digestive/Form/Encoding.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Digestive.Form.Encoding: how a browser has to send a form.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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

from prelude.Text.Digestive.Form.Field import Field  #7 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import File  #7 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import Form  #8 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import _List  #8 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import _Map  #8 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import _Metadata  #8 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import _Ref  #8 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import children  #8 (line in Coconut source)
from prelude.Text.Digestive.Form.Internal import toField  #8 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)


class _coconut_union_FormEncType(_coconut.union_base):  #14 (line in Coconut source)
    """
    data FormEncType = UrlEncoded | MultiPart
    -- a Monoid: files need MultiPart, and so does a form with any of them. It
    --  is shown as the type that goes into an HTML form
    """  #19 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UrlEncoded], _coconut.typing.Type[MultiPart]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FormEncType]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('UrlEncoded', 'MultiPart')  #14 (line in Coconut source)

    @staticmethod  #24 (line in Coconut source)
    def __mempty__() -> FormEncType:  #25 (line in Coconut source)
        return UrlEncoded()  #25 (line in Coconut source)


    def __mappend__(self: FormEncType, other: FormEncType) -> FormEncType:  # pyright: ignore[reportGeneralTypeIssues]  #27 (line in Coconut source)
        return other if self == UrlEncoded() else self  #28 (line in Coconut source)


    def __show__(self: FormEncType) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #30 (line in Coconut source)
        _coconut_case_match_to_0 = self  #30 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #31 (line in Coconut source)
        if TYPE_CHECKING:  #31 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #31 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, UrlEncoded):  #31 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is UrlEncoded and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, UrlEncoded, 'UrlEncoded', 0)  #31 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #31 (line in Coconut source)
                _coconut_case_match_check_0 = True  #31 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #31 (line in Coconut source)
            return "application/x-www-form-urlencoded"  #31 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #32 (line in Coconut source)
            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #32 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, MultiPart):  #32 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is MultiPart and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, MultiPart, 'MultiPart', 0)  #32 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #32 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #32 (line in Coconut source)
                return "multipart/form-data"  #32 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #30 (line in Coconut source)
            if TYPE_CHECKING:  #30 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #30 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, UrlEncoded) or _coconut.isinstance(_coconut_case_match_to_0, MultiPart):  #30 (line in Coconut source)
                    _coconut.match_already_handled()  #30 (line in Coconut source)
                else:  #30 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #30 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #30 (line in Coconut source)

        raise _coconut_MatchError('def __show__(self) -> str = match self:', _coconut_case_match_to_0)  #30 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #14 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FormEncType = _coconut.class_named(_coconut_py_str('FormEncType'))(_coconut_union_FormEncType)  #14 (line in Coconut source)
class UrlEncoded(_coconut_union_FormEncType, _coconut.collections.namedtuple("UrlEncoded", ()), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ()  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)

class MultiPart(_coconut_union_FormEncType, _coconut.collections.namedtuple("MultiPart", ()), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    FormEncType: _coconut.typing.TypeAlias = UrlEncoded | MultiPart  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_FormEncType.__union_variants__ = (UrlEncoded, MultiPart)  #14 (line in Coconut source)
    _coconut_union_FormEncType.__union__ = _coconut_union_FormEncType  #14 (line in Coconut source)
    FormEncType = _coconut_union_FormEncType  #14 (line in Coconut source)

def formTreeEncType(form: Form) -> FormEncType:  #35 (line in Coconut source)
    """
    formTreeEncType :: FormTree Identity v m a -> FormEncType
    -- (in Haskell, a file in a listOf is missed)
    """  #39 (line in Coconut source)
    return MultiPart() if any((f == File() for f in _fields(form))) else UrlEncoded()  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formTreeEncType)  #35 (line in Coconut source)


def _fields(form: Form) -> T.List[Field]:  #43 (line in Coconut source)
    return [field for part in _parts(form) for field in _field(part)]  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields)  #43 (line in Coconut source)


def _field(form: Form) -> T.List[Field]:  #47 (line in Coconut source)
    _coconut_where_found_0 = toField(form)  #49 (line in Coconut source)


    return [_coconut_where_found_0.x,] if (isinstance)(_coconut_where_found_0, Just) else []  #48 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #47 (line in Coconut source)


def _parts(form: Form) -> T.List[Form]:  #52 (line in Coconut source)
    return [form,] + [part for child in _children(form) for part in _parts(child)]  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #52 (line in Coconut source)


if TYPE_CHECKING:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def _children(form: Form) -> _coconut.typing.Sequence[Form]:  #56 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _Ref, '_Ref', 2)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _Map, '_Map', 2)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _Metadata, '_Metadata', 2)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _List, '_List', 3)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        if (_coconut.isinstance(form, _Ref) or _coconut.isinstance(form, _Map) or _coconut.isinstance(form, _Metadata)):  #58 (line in Coconut source)
            _coconut_case_form_0 = _coconut_sentinel  #58 (line in Coconut source)
            return _children(_coconut_case_form_0)  #58 (line in Coconut source)
        if _coconut.isinstance(form, _List):  #59 (line in Coconut source)
            single = _coconut.data_fields_tuple(_coconut.fields_of(_List)(form))[0]  #59 (line in Coconut source)
            indices = _coconut.data_fields_tuple(_coconut.fields_of(_List)(form))[2]  #59 (line in Coconut source)
            return [single, indices]  #59 (line in Coconut source)
        return children(form)  #60 (line in Coconut source)


else:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    @_coconut_match_params('0 form', {"form": 'Form', "return": '_coconut.typing.Sequence[Form]'})  #56 (line in Coconut source)
    def _children(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #56 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #56 (line in Coconut source)
        while True:  #56 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #56 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
            if not _coconut_match_check_0:  #58 (line in Coconut source)
                if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #58 (line in Coconut source)
                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                        _coconut_match_check_0 = True  #58 (line in Coconut source)
                if _coconut_match_check_0:  #58 (line in Coconut source)
                    _coconut_match_check_0 = False  #58 (line in Coconut source)
                    if not _coconut_match_check_0:  #58 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, _Ref if TYPE_CHECKING or _coconut_type(_Ref) is _coconut_type else _coconut_checkable(_Ref)):  #58 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, _Ref, '_Ref', 2)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #58 (line in Coconut source)
                                _coconut_match_set_name_form = _coconut_match_temp_3[1]  #58 (line in Coconut source)
                                _coconut_match_check_0 = True  #58 (line in Coconut source)
                        if _coconut_match_check_0:  #58 (line in Coconut source)
                            form = _coconut_match_set_name_form  #58 (line in Coconut source)

                    if not _coconut_match_check_0:  #58 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2  #58 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, _Map if TYPE_CHECKING or _coconut_type(_Map) is _coconut_type else _coconut_checkable(_Map)):  #58 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, _Map, '_Map', 2)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #58 (line in Coconut source)
                                _coconut_match_set_name_form = _coconut_match_temp_5[1]  #58 (line in Coconut source)
                                _coconut_match_check_0 = True  #58 (line in Coconut source)
                        if _coconut_match_check_0:  #58 (line in Coconut source)
                            form = _coconut_match_set_name_form  #58 (line in Coconut source)

                    if not _coconut_match_check_0:  #58 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_2  #58 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, _Metadata if TYPE_CHECKING or _coconut_type(_Metadata) is _coconut_type else _coconut_checkable(_Metadata)):  #58 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, _Metadata, '_Metadata', 2)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #58 (line in Coconut source)
                                _coconut_match_set_name_form = _coconut_match_temp_7[1]  #58 (line in Coconut source)
                                _coconut_match_check_0 = True  #58 (line in Coconut source)
                        if _coconut_match_check_0:  #58 (line in Coconut source)
                            form = _coconut_match_set_name_form  #58 (line in Coconut source)

                if _coconut_match_check_0:  #58 (line in Coconut source)

                    try:  #58 (line in Coconut source)
                        _coconut_tre_check_0 = _children is _coconut_recursive_func_0  #58 (line in Coconut source)
                    except _coconut.NameError:  #58 (line in Coconut source)
                        _coconut_tre_check_0 = False  #58 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #58 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(form)  #58 (line in Coconut source)
                        continue  #58 (line in Coconut source)
                    else:  #58 (line in Coconut source)
                        return _coconut_tail_call_of(_children)(form)  #58 (line in Coconut source)


            if not _coconut_match_check_0:  #59 (line in Coconut source)
                if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #59 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, _List if TYPE_CHECKING or _coconut_type(_List) is _coconut_type else _coconut_checkable(_List)):  #59 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, _List, '_List', 3)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #59 (line in Coconut source)
                            _coconut_match_set_name_single = _coconut_match_temp_9[0]  #59 (line in Coconut source)
                            _coconut_match_set_name_indices = _coconut_match_temp_9[2]  #59 (line in Coconut source)
                            if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                _coconut_match_check_0 = True  #59 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #59 (line in Coconut source)
                            _coconut_match_check_0 = None  #59 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, _List, '_List', 3, ())  #59 (line in Coconut source)
                if _coconut_match_check_0:  #59 (line in Coconut source)
                    single = _coconut_match_set_name_single  #59 (line in Coconut source)
                    indices = _coconut_match_set_name_indices  #59 (line in Coconut source)

                    return [single, indices]  #59 (line in Coconut source)

            if not _coconut_match_check_0:  #60 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("form" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("form")  #60 (line in Coconut source)
                    _coconut_match_set_name_form = _coconut_match_temp_10  #60 (line in Coconut source)
                    if not _coconut_match_kwargs:  #60 (line in Coconut source)
                        _coconut_match_check_0 = True  #60 (line in Coconut source)
                if _coconut_match_check_0:  #60 (line in Coconut source)
                    form = _coconut_match_set_name_form  #60 (line in Coconut source)

                    return _coconut_tail_call_of(children)(form)  #60 (line in Coconut source)



            if not _coconut_match_check_0:  #56 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _children', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #56 (line in Coconut source)
            return None  #56 (line in Coconut source)

    _coconut_recursive_func_0 = _children  #56 (line in Coconut source)



__all__ = ["FormEncType", "UrlEncoded", "MultiPart", "formTreeEncType"]  #63 (line in Coconut source)
