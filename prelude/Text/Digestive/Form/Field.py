#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc94378ac

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/Digestive/Form/Field.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Digestive.Form.Internal.Field: the fields of forms.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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

from prelude.Text.Digestive.Types import FileInput  #7 (line in Coconut source)
from prelude.Text.Digestive.Types import FormInput  #7 (line in Coconut source)
from prelude.Text.Digestive.Types import Get  #7 (line in Coconut source)
from prelude.Text.Digestive.Types import Method  #7 (line in Coconut source)
from prelude.Text.Digestive.Types import Post  #7 (line in Coconut source)
from prelude.Text.Digestive.Types import TextInput  #7 (line in Coconut source)
from prelude.Text.Digestive.Types import toPath  #7 (line in Coconut source)

#: [(group, [(identifier, (value, view))])]
if TYPE_CHECKING:  #12 (line in Coconut source)
    Groups = _coconut.TypeAliasType("Groups", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, (_coconut.typing.Tuple[T.Any, T.Any])])]])]')  # type: _coconut.typing.TypeAlias  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    Groups = _coconut_type_alias('Groups', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, (_coconut.typing.Tuple[T.Any, T.Any])])]])]', _coconut.globals())  #12 (line in Coconut source)



class _coconut_union_Field(_coconut.union_base):  #15 (line in Coconut source)
    """
    data Field v a where
        Singleton :: a -> Field v a
        Text :: Text -> Field v Text
        Choice :: [(Text, [(Text, (a, v))])] -> [Int] -> Field v [(a, Int)]
        Bool :: Bool -> Field v Bool
        File :: Field v [FilePath]
    -- one element of a form, with its default
    """  #24 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Singleton], _coconut.typing.Type[Text], _coconut.typing.Type[Choice], _coconut.typing.Type[Bool], _coconut.typing.Type[File]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Field]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('Singleton', 'Text', 'Choice', 'Bool', 'File')  #15 (line in Coconut source)

    def __show__(self: Field) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #32 (line in Coconut source)
        _coconut_case_match_to_0 = self  #32 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
        if TYPE_CHECKING:  #33 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #33 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Singleton):  #33 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Singleton and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Singleton, 'Singleton', 1)  #33 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #33 (line in Coconut source)
                _coconut_case_match_check_0 = True  #33 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #33 (line in Coconut source)
            return "Singleton _"  #33 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #34 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #34 (line in Coconut source)
                s = _coconut.unmatched  #34 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Text):  #34 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Text and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Text, 'Text', 1)  #34 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #34 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_1[0]  #34 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_case_match_check_0:  #34 (line in Coconut source)
                s = _coconut_match_set_name_s  #34 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #34 (line in Coconut source)
                return f'Text "{s}"'  #34 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #35 (line in Coconut source)
            if TYPE_CHECKING:  #35 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #35 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Choice):  #35 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Choice and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, Choice, 'Choice', 2)  #35 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #35 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #35 (line in Coconut source)
                return "Choice _ _"  #35 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #36 (line in Coconut source)
            if TYPE_CHECKING:  #36 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #36 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #36 (line in Coconut source)
                b = _coconut.unmatched  #36 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Bool):  #36 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Bool and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Bool, 'Bool', 1)  #36 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #36 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_3[0]  #36 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_case_match_check_0:  #36 (line in Coconut source)
                b = _coconut_match_set_name_b  #36 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #36 (line in Coconut source)
                return f"Bool {b}"  #36 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #37 (line in Coconut source)
            if TYPE_CHECKING:  #37 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #37 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, File):  #37 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is File and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, File, 'File', 0)  #37 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #37 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #37 (line in Coconut source)
                return "File"  #37 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #32 (line in Coconut source)
            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #32 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Singleton) or _coconut.isinstance(_coconut_case_match_to_0, Text) or _coconut.isinstance(_coconut_case_match_to_0, Choice) or _coconut.isinstance(_coconut_case_match_to_0, Bool) or _coconut.isinstance(_coconut_case_match_to_0, File):  #32 (line in Coconut source)
                    _coconut.match_already_handled()  #32 (line in Coconut source)
                else:  #32 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #32 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #32 (line in Coconut source)

        raise _coconut_MatchError('def __show__(self) -> str = match self:', _coconut_case_match_to_0)  #32 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #15 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Field = _coconut.class_named(_coconut_py_str('Field'))(_coconut_union_Field)  #15 (line in Coconut source)
class Singleton(_coconut_union_Field, _coconut.NamedTuple("Singleton", [("x", 'T.Any')]), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('x',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        x: T.Any  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #25 (line in Coconut source)
class Text(_coconut_union_Field, _coconut.NamedTuple("Text", [("default", 'str')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('default',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        default: str  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (default,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('default',))  #26 (line in Coconut source)
class Choice(_coconut_union_Field, _coconut.NamedTuple("Choice", [("groups", 'Groups'), ("defaults", '_coconut.typing.Sequence[int]')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('groups', 'defaults')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        groups: Groups  #27 (line in Coconut source)
        defaults: _coconut.typing.Sequence[int]  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (groups, defaults,) = _coconut.data_field_getters(2)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('groups', 'defaults'))  #27 (line in Coconut source)
class Bool(_coconut_union_Field, _coconut.NamedTuple("Bool", [("default", 'bool')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('default',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        default: bool  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (default,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('default',))  #28 (line in Coconut source)
class File(_coconut_union_Field, _coconut.collections.namedtuple("File", ()), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    Field: _coconut.typing.TypeAlias = Singleton | Text | Choice | Bool | File  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union_Field.__union_variants__ = (Singleton, Text, Choice, Bool, File)  #15 (line in Coconut source)
    _coconut_union_Field.__union__ = _coconut_union_Field  #15 (line in Coconut source)
    Field = _coconut_union_Field  #15 (line in Coconut source)

def choicesOf(groups: Groups) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, (_coconut.typing.Tuple[T.Any, T.Any])])]:  #40 (line in Coconut source)
    """The choices of every group."""  #41 (line in Coconut source)
    return [item for _, items in groups for item in items]  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choicesOf)  #40 (line in Coconut source)


if TYPE_CHECKING:  #45 (line in Coconut source)
    def evalField(method: Method, inputs: _coconut.typing.Sequence[FormInput], field: Field) -> T.Any:  #45 (line in Coconut source)
        """
    evalField :: Method -> [FormInput] -> Field v a -> a
    -- a field's value, given what was sent for it
    """  #45 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TextInput, 'TextInput', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TextInput, 'TextInput', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Get, 'Get', 0)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Post, 'Post', 0)  # type: _coconut_matched_fields  #62 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Get, 'Get', 0)  # type: _coconut_matched_fields  #63 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Post, 'Post', 0)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, TextInput, 'TextInput', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Post, 'Post', 0)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Post, 'Post', 0)  # type: _coconut_matched_fields  #66 (line in Coconut source)
        if _coconut.isinstance(field, Singleton):  #51 (line in Coconut source)
            x = field.x  #51 (line in Coconut source)
            return x  #51 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((inputs,)))  #52 (line in Coconut source)
        _coconut_case_item_0 = inputs  #52 (line in Coconut source)
        if _coconut.isinstance(field, Text) and _coconut.bool():  #52 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #52 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #52 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, TextInput)  #52 (line in Coconut source)
            _coconut_case_s_0 = _coconut.data_fields_tuple(_coconut.fields_of(TextInput)(_coconut_case_item_1))[0]  #52 (line in Coconut source)
            return _coconut_case_s_0  #52 (line in Coconut source)
        if _coconut.isinstance(field, Text):  #53 (line in Coconut source)
            _coconut_case_s_1 = field.default  #53 (line in Coconut source)
            return _coconut_case_s_1  #53 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((inputs,)))  #54 (line in Coconut source)
        _coconut_case_item_2 = inputs  #54 (line in Coconut source)
        if _coconut.isinstance(field, Choice) and _coconut.bool():  #54 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #54 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) >= 1  #54 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, TextInput)  #54 (line in Coconut source)
            _coconut_case_inputs_0 = _coconut_case_item_2  #54 (line in Coconut source)
            _coconut_case_groups_0 = field.groups  #54 (line in Coconut source)
            _coconut_where_items_0 = choicesOf(_coconut_case_groups_0)  #56 (line in Coconut source)
            _coconut_where_names_0 = [name for name, _ in _coconut_where_items_0]  #57 (line in Coconut source)
            _coconut_where_chosen_0 = [_chosen(_coconut_where_names_0, s.text) for s in _coconut_case_inputs_0 if (isinstance)(s, TextInput)]  #58 (line in Coconut source)
            return [(_coconut_where_items_0[i][1][0], i) for i in _coconut_where_chosen_0 if i is not None]  #55 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Get, _coconut.typing.cast(Get, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #59 (line in Coconut source)
        if _coconut.is_instance(method, _coconut_case_instance_0) and _coconut.isinstance(field, Choice):  #59 (line in Coconut source)
            _coconut_case_groups_1 = field.groups  #59 (line in Coconut source)
            defaults = field.defaults  #59 (line in Coconut source)
            _coconut_where_items_1 = choicesOf(_coconut_case_groups_1)  #61 (line in Coconut source)
            return [(_coconut_where_items_1[i][1][0], i) for i in defaults]  #60 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(Post, _coconut.typing.cast(Post, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #62 (line in Coconut source)
        if _coconut.is_instance(method, _coconut_case_instance_1) and _coconut.isinstance(field, Choice):  #62 (line in Coconut source)
            return []  #62 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Get, _coconut.typing.cast(Get, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #63 (line in Coconut source)
        if _coconut.is_instance(method, _coconut_case_instance_2) and _coconut.isinstance(field, Bool):  #63 (line in Coconut source)
            b = field.default  #63 (line in Coconut source)
            return b  #63 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Post, _coconut.typing.cast(Post, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #64 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((inputs,)))  #64 (line in Coconut source)
        _coconut_case_item_4 = inputs  #64 (line in Coconut source)
        if _coconut.is_instance(method, _coconut_case_instance_3) and _coconut.isinstance(field, Bool) and _coconut.bool():  #64 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #64 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) >= 1  #64 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #64 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, TextInput)  #64 (line in Coconut source)
            _coconut_case_s_2 = _coconut.data_fields_tuple(_coconut.fields_of(TextInput)(_coconut_case_item_5))[0]  #64 (line in Coconut source)
            return _coconut_case_s_2 == "on"  #64 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Post, _coconut.typing.cast(Post, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #65 (line in Coconut source)
        if _coconut.is_instance(method, _coconut_case_instance_4) and _coconut.isinstance(field, Bool):  #65 (line in Coconut source)
            return False  #65 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Post, _coconut.typing.cast(Post, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #66 (line in Coconut source)
        if _coconut.is_instance(method, _coconut_case_instance_5) and _coconut.isinstance(field, File):  #66 (line in Coconut source)
            return [s.path for s in inputs if (isinstance)(s, FileInput)]  #66 (line in Coconut source)
        if _coconut.isinstance(field, File):  #67 (line in Coconut source)
            return []  #67 (line in Coconut source)


        raise _coconut.NotImplementedError  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    @_coconut_match_params('3 method, inputs, field', {"method": 'Method', "inputs": '_coconut.typing.Sequence[FormInput]', "field": 'Field', "return": 'T.Any'})  #45 (line in Coconut source)
    def evalField(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)
        """
    evalField :: Method -> [FormInput] -> Field v a -> a
    -- a field's value, given what was sent for it
    """  #45 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
        if not TYPE_CHECKING:  #45 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_temp_6 = _coconut_match_temp_7 = _coconut_sentinel  #45 (line in Coconut source)
        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if _coconut_match_args_len == 3:  #51 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2]  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Singleton):  #51 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Singleton and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Singleton, 'Singleton', 1)  #51 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #51 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                x = _coconut_match_set_name_x  #51 (line in Coconut source)

                return x  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if not TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 3 else -1  #52 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #52 (line in Coconut source)
                if _coconut_match_args_len == 3:  #52 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #52 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2]  #52 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) >= 1) and (_coconut.isinstance(_coconut_match_temp_11, Text)):  #52 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10[0]  #52 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Text and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Text, 'Text', 1)  #52 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_12, TextInput if TYPE_CHECKING or _coconut_type(TextInput) is _coconut_type else _coconut_checkable(TextInput))) and (_coconut_match_temp_13 is not None):  #52 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_12, TextInput, 'TextInput', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #52 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_5[0]  #52 (line in Coconut source)
                                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                    _coconut_match_check_0 = True  #52 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #52 (line in Coconut source)
                                _coconut_match_check_0 = None  #52 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_12, TextInput, 'TextInput', 1, ())  #52 (line in Coconut source)
                if _coconut_match_check_0:  #52 (line in Coconut source)
                    s = _coconut_match_set_name_s  #52 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #52 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [TextInput(s)] + _, Text(_))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #52 (line in Coconut source)

                    return s  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if _coconut_match_args_len == 3:  #53 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Text):  #53 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Text and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Text, 'Text', 1)  #53 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #53 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_15[0]  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                s = _coconut_match_set_name_s  #53 (line in Coconut source)

                return s  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #54 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("inputs" not in _coconut_match_kwargs):  #54 (line in Coconut source)
                    _coconut_match_set_name_inputs = _coconut_match_args[1]  #54 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #54 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2]  #54 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) >= 1) and (_coconut.isinstance(_coconut_match_temp_17, Choice)):  #54 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_16[0]  #54 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Choice and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, Choice, 'Choice', 2)  #54 (line in Coconut source)
                        if ((not TYPE_CHECKING and _coconut_match_temp_5 is _coconut_match_temp_18 or _coconut.isinstance(_coconut_match_temp_18, TextInput if TYPE_CHECKING or _coconut_type(TextInput) is _coconut_type else _coconut_checkable(TextInput)))) and (_coconut_match_temp_19 is not None):  #54 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, TextInput, 'TextInput', 1) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #54 (line in Coconut source)
                            _coconut_match_set_name_groups = _coconut_match_temp_19[0]  #54 (line in Coconut source)
                            if _coconut_match_temp_20 is not None:  #54 (line in Coconut source)
                                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                    _coconut_match_check_0 = True  #54 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #54 (line in Coconut source)
                                _coconut_match_check_0 = None  #54 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_18, TextInput, 'TextInput', 1, ())  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    inputs = _coconut_match_set_name_inputs  #54 (line in Coconut source)
                    groups = _coconut_match_set_name_groups  #54 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #54 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [TextInput(_)] + _ as inputs, Choice(groups, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)

                    _coconut_where_items_0 = choicesOf(groups)  #56 (line in Coconut source)
                    _coconut_where_names_0 = [name for name, _ in _coconut_where_items_0]  #57 (line in Coconut source)
                    _coconut_where_chosen_0 = [_chosen(_coconut_where_names_0, s.text) for s in inputs if (isinstance)(s, TextInput)]  #58 (line in Coconut source)
                    return [(_coconut_where_items_0[i][1][0], i) for i in _coconut_where_chosen_0 if i is not None]  #55 (line in Coconut source)


        if not _coconut_match_check_0:  #59 (line in Coconut source)
            if not TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Get if TYPE_CHECKING or _coconut_type(Get) is _coconut_type else _coconut_checkable(Get))) if _coconut_match_args_len == 3 else False  #59 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #59 (line in Coconut source)
                if _coconut_match_args_len == 3:  #59 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #59 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[2]  #59 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_21, Get if TYPE_CHECKING or _coconut_type(Get) is _coconut_type else _coconut_checkable(Get)))) and (_coconut.isinstance(_coconut_match_temp_22, Choice)):  #59 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_21, Get, 'Get', 0)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Choice and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, Choice, 'Choice', 2)  #59 (line in Coconut source)
                        if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_23 is not None):  #59 (line in Coconut source)
                            _coconut_match_set_name_groups = _coconut_match_temp_23[0]  #59 (line in Coconut source)
                            _coconut_match_set_name_defaults = _coconut_match_temp_23[1]  #59 (line in Coconut source)
                            if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                _coconut_match_check_0 = True  #59 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #59 (line in Coconut source)
                            _coconut_match_check_0 = None  #59 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_21, Get, 'Get', 0, ())  #59 (line in Coconut source)
                if _coconut_match_check_0:  #59 (line in Coconut source)
                    groups = _coconut_match_set_name_groups  #59 (line in Coconut source)
                    defaults = _coconut_match_set_name_defaults  #59 (line in Coconut source)

                    _coconut_where_items_1 = choicesOf(groups)  #61 (line in Coconut source)
                    return [(_coconut_where_items_1[i][1][0], i) for i in defaults]  #60 (line in Coconut source)


        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if not TYPE_CHECKING:  #62 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Post if TYPE_CHECKING or _coconut_type(Post) is _coconut_type else _coconut_checkable(Post))) if _coconut_match_args_len == 3 else False  #62 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #62 (line in Coconut source)
                if _coconut_match_args_len == 3:  #62 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #62 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[2]  #62 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_24, Post if TYPE_CHECKING or _coconut_type(Post) is _coconut_type else _coconut_checkable(Post)))) and (_coconut.isinstance(_coconut_match_temp_25, Choice)):  #62 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_24, Post, 'Post', 0)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Choice and _coconut.len(_coconut_match_temp_25) == 2 else _coconut_match_data_fields(_coconut_match_temp_25, Choice, 'Choice', 2)  #62 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_26 is not None):  #62 (line in Coconut source)
                            if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                _coconut_match_check_0 = True  #62 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #62 (line in Coconut source)
                            _coconut_match_check_0 = None  #62 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_24, Post, 'Post', 0, ())  #62 (line in Coconut source)
                if _coconut_match_check_0:  #62 (line in Coconut source)

                    return []  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #63 (line in Coconut source)
                if _coconut_match_args_len == 3:  #63 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #63 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[2]  #63 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_27, Get if TYPE_CHECKING or _coconut_type(Get) is _coconut_type else _coconut_checkable(Get)))) and (_coconut.isinstance(_coconut_match_temp_28, Bool)):  #63 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Get, 'Get', 0) if TYPE_CHECKING or _coconut_match_temp_6 is not _coconut_match_temp_27 else _coconut_match_temp_27  # type: _coconut_matched_fields  #63 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Bool and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, Bool, 'Bool', 1)  #63 (line in Coconut source)
                        if (_coconut_match_temp_29 is not None) and (_coconut_match_temp_30 is not None):  #63 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_30[0]  #63 (line in Coconut source)
                            if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                _coconut_match_check_0 = True  #63 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #63 (line in Coconut source)
                            _coconut_match_check_0 = None  #63 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_27, Get, 'Get', 0, ())  #63 (line in Coconut source)
                if _coconut_match_check_0:  #63 (line in Coconut source)
                    b = _coconut_match_set_name_b  #63 (line in Coconut source)

                    return b  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #64 (line in Coconut source)
                if _coconut_match_args_len == 3:  #64 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #64 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1]  #64 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2]  #64 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_31, Post if TYPE_CHECKING or _coconut_type(Post) is _coconut_type else _coconut_checkable(Post)))) and ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_32, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_32) >= 1) and (_coconut.isinstance(_coconut_match_temp_33, Bool)):  #64 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_31, Post, 'Post', 0) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_match_temp_31 else _coconut_match_temp_31  # type: _coconut_matched_fields  #64 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_32[0]  #64 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Bool and _coconut.len(_coconut_match_temp_33) == 1 else _coconut_match_data_fields(_coconut_match_temp_33, Bool, 'Bool', 1)  #64 (line in Coconut source)
                        if (_coconut_match_temp_34 is not None) and ((not TYPE_CHECKING and _coconut_match_temp_5 is _coconut_match_temp_35 or _coconut.isinstance(_coconut_match_temp_35, TextInput if TYPE_CHECKING or _coconut_type(TextInput) is _coconut_type else _coconut_checkable(TextInput)))) and (_coconut_match_temp_36 is not None):  #64 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, TextInput, 'TextInput', 1) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_match_temp_35 else _coconut_match_temp_35  # type: _coconut_matched_fields  #64 (line in Coconut source)
                            if _coconut_match_temp_37 is not None:  #64 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_37[0]  #64 (line in Coconut source)
                                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                    _coconut_match_check_0 = True  #64 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #64 (line in Coconut source)
                                _coconut_match_check_0 = None  #64 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_35, TextInput, 'TextInput', 1, ())  #64 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #64 (line in Coconut source)
                            _coconut_match_check_0 = None  #64 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_31, Post, 'Post', 0, ())  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)
                    s = _coconut_match_set_name_s  #64 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #64 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Post(), [TextInput(s)] + _, Bool(_))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #64 (line in Coconut source)

                    return s == "on"  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #65 (line in Coconut source)
                if _coconut_match_args_len == 3:  #65 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #65 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[2]  #65 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_38, Post if TYPE_CHECKING or _coconut_type(Post) is _coconut_type else _coconut_checkable(Post)))) and (_coconut.isinstance(_coconut_match_temp_39, Bool)):  #65 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, Post, 'Post', 0) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_match_temp_38 else _coconut_match_temp_38  # type: _coconut_matched_fields  #65 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is Bool and _coconut.len(_coconut_match_temp_39) == 1 else _coconut_match_data_fields(_coconut_match_temp_39, Bool, 'Bool', 1)  #65 (line in Coconut source)
                        if (_coconut_match_temp_40 is not None) and (_coconut_match_temp_41 is not None):  #65 (line in Coconut source)
                            if not _coconut_match_kwargs:  #65 (line in Coconut source)
                                _coconut_match_check_0 = True  #65 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #65 (line in Coconut source)
                            _coconut_match_check_0 = None  #65 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_38, Post, 'Post', 0, ())  #65 (line in Coconut source)
                if _coconut_match_check_0:  #65 (line in Coconut source)

                    return False  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #66 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("inputs" not in _coconut_match_kwargs):  #66 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  #66 (line in Coconut source)
                    _coconut_match_set_name_inputs = _coconut_match_args[1]  #66 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[2]  #66 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_42, Post if TYPE_CHECKING or _coconut_type(Post) is _coconut_type else _coconut_checkable(Post)))) and (_coconut.isinstance(_coconut_match_temp_43, File)):  #66 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, Post, 'Post', 0) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_match_temp_42 else _coconut_match_temp_42  # type: _coconut_matched_fields  #66 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is File and _coconut.len(_coconut_match_temp_43) == 0 else _coconut_match_data_fields(_coconut_match_temp_43, File, 'File', 0)  #66 (line in Coconut source)
                        if (_coconut_match_temp_44 is not None) and (_coconut_match_temp_45 is not None):  #66 (line in Coconut source)
                            if not _coconut_match_kwargs:  #66 (line in Coconut source)
                                _coconut_match_check_0 = True  #66 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #66 (line in Coconut source)
                            _coconut_match_check_0 = None  #66 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_42, Post, 'Post', 0, ())  #66 (line in Coconut source)
                if _coconut_match_check_0:  #66 (line in Coconut source)
                    inputs = _coconut_match_set_name_inputs  #66 (line in Coconut source)

                    return [s.path for s in inputs if (isinstance)(s, FileInput)]  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if _coconut_match_args_len == 3:  #67 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2]  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, File):  #67 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is File and _coconut.len(_coconut_match_temp_46) == 0 else _coconut_match_data_fields(_coconut_match_temp_46, File, 'File', 0)  #67 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)

                return []  #67 (line in Coconut source)



        if not _coconut_match_check_0:  #45 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def evalField', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #45 (line in Coconut source)




@_coconut_tco  #70 (line in Coconut source)
def _chosen(names: _coconut.typing.Sequence[str], sent: str) -> _coconut.typing.Optional[int]:  #70 (line in Coconut source)
    """
    Which choice was sent, as "2" or as "foo.bar.2". Haskell's only looks at
    what's after the last dot, which misses names that have dots themselves.
    """  #74 (line in Coconut source)
    if sent in names:  #75 (line in Coconut source)
        return _coconut_tail_call_of(names.index)(sent)  #75 (line in Coconut source)
    return max(  #75 (line in Coconut source)
        [i for i, name in enumerate(names) if name and _ends_with(sent, name)],  #76 (line in Coconut source)
        key=lambda i: len(names[i]),  #77 (line in Coconut source)
        default=None)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chosen)  #70 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _ends_with(sent: str, name: str) -> bool:  #82 (line in Coconut source)
    return _coconut_tail_call_of(".".join(toPath(sent)).endswith)("." + name)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ends_with)  #82 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    def fieldMapView(func: _coconut.typing.Callable[[T.Any], T.Any], field: Field) -> Field:  #86 (line in Coconut source)
        """
    fieldMapView :: (v -> w) -> Field v a -> Field w a
    """  #86 (line in Coconut source)

        if _coconut.isinstance(field, Choice):  #91 (line in Coconut source)
            groups = field.groups  #91 (line in Coconut source)
            defaults = field.defaults  #91 (line in Coconut source)
            return Choice([  #91 (line in Coconut source)
                    (group, [(name, (x, func(view))) for name, (x, view) in items])  #93 (line in Coconut source)
                    for group, items in groups],  #94 (line in Coconut source)
                defaults)  #96 (line in Coconut source)
        return field  #98 (line in Coconut source)


else:  #86 (line in Coconut source)
    @_coconut_match_params('0 func, field', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "field": 'Field', "return": 'Field'})  #86 (line in Coconut source)
    def fieldMapView(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        """
    fieldMapView :: (v -> w) -> Field v a -> Field w a
    """  #86 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        if not _coconut_match_check_1:  #91 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #91 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #91 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Choice):  #91 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is Choice and _coconut.len(_coconut_match_temp_48) == 2 else _coconut_match_data_fields(_coconut_match_temp_48, Choice, 'Choice', 2)  #91 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #91 (line in Coconut source)
                        _coconut_match_set_name_groups = _coconut_match_temp_49[0]  #91 (line in Coconut source)
                        _coconut_match_set_name_defaults = _coconut_match_temp_49[1]  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_1 = True  #91 (line in Coconut source)
            if _coconut_match_check_1:  #91 (line in Coconut source)
                func = _coconut_match_set_name_func  #91 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #91 (line in Coconut source)
                defaults = _coconut_match_set_name_defaults  #91 (line in Coconut source)

                return Choice([  #91 (line in Coconut source)
                        (group, [(name, (x, func(view))) for name, (x, view) in items])  #93 (line in Coconut source)
                        for group, items in groups],  #94 (line in Coconut source)
                    defaults)  #96 (line in Coconut source)

        if not _coconut_match_check_1:  #98 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("field" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("field")  #98 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_temp_50  #98 (line in Coconut source)
                if not _coconut_match_kwargs:  #98 (line in Coconut source)
                    _coconut_match_check_1 = True  #98 (line in Coconut source)
            if _coconut_match_check_1:  #98 (line in Coconut source)
                field = _coconut_match_set_name_field  #98 (line in Coconut source)

                return field  #98 (line in Coconut source)



        if _coconut_match_check_1 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fieldMapView', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)




__all__ = [  #101 (line in Coconut source)
    "Groups",  #102 (line in Coconut source)
    "Field",  #103 (line in Coconut source)
    "Singleton",  #104 (line in Coconut source)
    "Text",  #105 (line in Coconut source)
    "Choice",  #106 (line in Coconut source)
    "Bool",  #107 (line in Coconut source)
    "File",  #108 (line in Coconut source)
    "choicesOf",  #109 (line in Coconut source)
    "evalField",  #110 (line in Coconut source)
    "fieldMapView"]  #111 (line in Coconut source)
