#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe80bbf

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Fields/Pretty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Fields.Pretty: writes fields and sections as .cabal files have
them.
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

from prelude.Distribution.Fields.Field import AnyField  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import Field  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import FieldLine  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import Name  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import SecArgOther  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import Section  #8 (line in Coconut source)
from prelude.Distribution.Fields.Field import SectionArg  #8 (line in Coconut source)
from prelude.Distribution.Pretty import showToken  #17 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #18 (line in Coconut source)
from prelude.Text.PrettyPrint import hsep  #18 (line in Coconut source)
from prelude.Text.PrettyPrint import render  #18 (line in Coconut source)
from prelude.Text.PrettyPrint import renderStyle  #18 (line in Coconut source)
from prelude.Text.PrettyPrint import style  #18 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #18 (line in Coconut source)
from prelude.Text.PrettyPrint import vcat  #18 (line in Coconut source)
from prelude.base.deriving import Foldable  #19 (line in Coconut source)
from prelude.base.deriving import Functor  #19 (line in Coconut source)
from prelude.base.deriving import Traversable  #19 (line in Coconut source)
from prelude.base.deriving import deriving  #19 (line in Coconut source)
from prelude.base.foldable import traverse  #20 (line in Coconut source)


class _coconut_union_CommentPosition(_coconut.union_base):  #23 (line in Coconut source)
    """
    data CommentPosition = CommentBefore [String] | CommentAfter [String] | NoComment
    -- lines to write before or after something
    """  #27 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    if TYPE_CHECKING:  #23 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CommentBefore], _coconut.typing.Type[CommentAfter], _coconut.typing.Type[NoComment]], ...]]'  #23 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CommentPosition]]'  #23 (line in Coconut source)
    else:  #23 (line in Coconut source)
        _coconut_union_variants = ('CommentBefore', 'CommentAfter', 'NoComment')  #23 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CommentPosition = _coconut.class_named(_coconut_py_str('CommentPosition'))(_coconut_union_CommentPosition)  #23 (line in Coconut source)
class CommentBefore(_coconut_union_CommentPosition, _coconut.NamedTuple("CommentBefore", [("lines", '_coconut.typing.Sequence[str]')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('lines',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        lines: _coconut.typing.Sequence[str]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lines,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lines',))  #29 (line in Coconut source)
class CommentAfter(_coconut_union_CommentPosition, _coconut.NamedTuple("CommentAfter", [("lines", '_coconut.typing.Sequence[str]')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('lines',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        lines: _coconut.typing.Sequence[str]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lines,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lines',))  #30 (line in Coconut source)
class NoComment(_coconut_union_CommentPosition, _coconut.collections.namedtuple("NoComment", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)



if TYPE_CHECKING:  #23 (line in Coconut source)
    CommentPosition: _coconut.typing.TypeAlias = CommentBefore | CommentAfter | NoComment  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _coconut_union_CommentPosition.__union_variants__ = (CommentBefore, CommentAfter, NoComment)  #23 (line in Coconut source)
    _coconut_union_CommentPosition.__union__ = _coconut_union_CommentPosition  #23 (line in Coconut source)
    CommentPosition = _coconut_union_CommentPosition  #23 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #35 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_type_first_AnyPrettyField(_coconut.type_first['AnyPrettyField']): pass  # pyright: ignore[reportMissingTypeArgument]  #35 (line in Coconut source)
@deriving(Functor, Foldable, Traversable)  #34 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('AnyPrettyField'))  #35 (line in Coconut source)
class _coconut_union_AnyPrettyField(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
    """
    data PrettyField ann = PrettyField ann FieldName Doc
        | PrettySection ann FieldName [Doc] [PrettyField ann] | PrettyEmpty
        deriving (Functor, Foldable, Traversable)
    """  #40 (line in Coconut source)

    __slots__ = ()  #35 (line in Coconut source)
    if TYPE_CHECKING:  #35 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_AnyPrettyField[_coconut.typing.Any]], ...]]'  #35 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyPrettyField[_coconut.typing.Any]]]'  #35 (line in Coconut source)
    else:  #35 (line in Coconut source)
        _coconut_union_variants = ('PrettyField', 'PrettySection', 'PrettyEmpty')  #35 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_tuple_PrettyField(_coconut.typing.Tuple['_coconut_typevar_A_0', 'str', 'Doc'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
        pass  #42 (line in Coconut source)
    class _coconut_data_fields_PrettyField(_coconut_type_first_AnyPrettyField, _coconut_data_tuple_PrettyField[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
        __match_args__ = ('ann', 'name', 'doc')  #42 (line in Coconut source)
        def __new__(cls, ann: '_coconut_typevar_A_0', name: 'str', doc: 'Doc'):  #42 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def ann(self) -> '_coconut_typevar_A_0':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def name(self) -> 'str':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def doc(self) -> 'Doc':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    class _coconut_data_fields_PrettyField(_coconut.NamedTuple("PrettyField", [("ann", '_coconut_typevar_A_0'), ("name", 'str'), ("doc", 'Doc')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
        __slots__ = ()  #42 (line in Coconut source)
class PrettyField(_coconut_union_AnyPrettyField[_coconut_typevar_A_0], _coconut_data_fields_PrettyField[_coconut_typevar_A_0], _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('ann', 'name', 'doc')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        ann: _coconut_typevar_A_0  #42 (line in Coconut source)
        name: str  #42 (line in Coconut source)
        doc: Doc  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann, name, doc,) = _coconut.data_field_getters(3)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ann', 'name', 'doc'))  #42 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_tuple_PrettySection(_coconut.typing.Tuple['_coconut_typevar_A_0', 'str', '_coconut.typing.Sequence[Doc]', '_coconut.typing.Sequence[AnyPrettyField[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        pass  #43 (line in Coconut source)
    class _coconut_data_fields_PrettySection(_coconut_type_first_AnyPrettyField, _coconut_data_tuple_PrettySection[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        __match_args__ = ('ann', 'name', 'args', 'fields')  #43 (line in Coconut source)
        def __new__(cls, ann: '_coconut_typevar_A_0', name: 'str', args: '_coconut.typing.Sequence[Doc]', fields: '_coconut.typing.Sequence[AnyPrettyField[_coconut_typevar_A_0]]'):  #43 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def ann(self) -> '_coconut_typevar_A_0':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def name(self) -> 'str':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def args(self) -> '_coconut.typing.Sequence[Doc]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def fields(self) -> '_coconut.typing.Sequence[AnyPrettyField[_coconut_typevar_A_0]]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_PrettySection(_coconut.NamedTuple("PrettySection", [("ann", '_coconut_typevar_A_0'), ("name", 'str'), ("args", '_coconut.typing.Sequence[Doc]'), ("fields", '_coconut.typing.Sequence[AnyPrettyField[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
class PrettySection(_coconut_union_AnyPrettyField[_coconut_typevar_A_0], _coconut_data_fields_PrettySection[_coconut_typevar_A_0], _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('ann', 'name', 'args', 'fields')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        ann: _coconut_typevar_A_0  #43 (line in Coconut source)
        name: str  #43 (line in Coconut source)
        args: _coconut.typing.Sequence[Doc]  #43 (line in Coconut source)
        fields: _coconut.typing.Sequence[AnyPrettyField[_coconut_typevar_A_0]]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann, name, args, fields,) = _coconut.data_field_getters(4)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ann', 'name', 'args', 'fields'))  #43 (line in Coconut source)
class PrettyEmpty(_coconut_union_AnyPrettyField[_coconut_typevar_A_0], _coconut.collections.namedtuple("PrettyEmpty", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)



if TYPE_CHECKING:  #35 (line in Coconut source)
    _coconut_never_type_AnyPrettyField: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_PrettyField[_coconut.typing.Any], _coconut_data_tuple_PrettySection[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #35 (line in Coconut source)
    AnyPrettyField: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_AnyPrettyField, PrettyField[_coconut_typevar_A_0], PrettySection[_coconut_typevar_A_0], PrettyEmpty[_coconut_typevar_A_0]]  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _coconut_union_AnyPrettyField.__union_variants__ = (PrettyField, PrettySection, PrettyEmpty)  #35 (line in Coconut source)
    _coconut_union_AnyPrettyField.__union__ = _coconut_union_AnyPrettyField  #35 (line in Coconut source)
    AnyPrettyField = _coconut_union_AnyPrettyField  #35 (line in Coconut source)

class _Block(_coconut.NamedTuple("_Block", [("before", 'bool'), ("after", 'bool'), ("lines", '_coconut.typing.Sequence[str]')])):  #47 (line in Coconut source)
    """
    Lines, and whether they need an empty one before or after them.
    """  #50 (line in Coconut source)


    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('before', 'after', 'lines')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        before: bool  #47 (line in Coconut source)
        after: bool  #47 (line in Coconut source)
        lines: _coconut.typing.Sequence[str]  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, after, lines,) = _coconut.data_field_getters(3)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'after', 'lines'))  #47 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #53 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def showFields(  #53 (line in Coconut source)
    comments: _coconut.typing.Callable[[_coconut_typevar_A_1], CommentPosition],  #54 (line in Coconut source)
    fields: _coconut.typing.Sequence[AnyPrettyField[_coconut_typevar_A_1]]  #55 (line in Coconut source)
    ) -> str:  #56 (line in Coconut source)
    """
    showFields :: (ann -> CommentPosition) -> [PrettyField ann] -> String
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(showFields_)(comments, lambda _ann, lines: lines, 4, fields)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFields)  #53 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #63 (line in Coconut source)

def showFields_(  #63 (line in Coconut source)
    comments: _coconut.typing.Callable[[_coconut_typevar_A_2], CommentPosition],  #64 (line in Coconut source)
    post: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut.typing.Sequence[str]], _coconut.typing.Sequence[str]],  #65 (line in Coconut source)
    indent: int,  #66 (line in Coconut source)
    fields: _coconut.typing.Sequence[AnyPrettyField[_coconut_typevar_A_2]]  #67 (line in Coconut source)
    ) -> str:  #68 (line in Coconut source)
    """
    showFields' :: (ann -> CommentPosition) -> (ann -> [String] -> [String]) -> Int
        -> [PrettyField ann] -> String
    -- post can change the lines of each field or section's header; indent is how
    --  far to indent what's in them
    """  #74 (line in Coconut source)
    return "".join(  #75 (line in Coconut source)
        [f"{line}\n" for line in _rendered(comments, post, " " * max(indent, 1), fields)])  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFields_)  #63 (line in Coconut source)


def _rendered(  #80 (line in Coconut source)
    comments: T.Any,  #81 (line in Coconut source)
    post: T.Any,  #82 (line in Coconut source)
    indent: str,  #83 (line in Coconut source)
    fields: _coconut.typing.Sequence[AnyPrettyField[T.Any]]) -> _coconut.typing.Sequence[str]:  #84 (line in Coconut source)
    _coconut_where_width_0 = max(  #94 (line in Coconut source)
        (len(f.name) for f in fields if (_coconut.isinstance)(f, PrettyField)), default=0)  #95 (line in Coconut source)
    _coconut_where_blocks_0 = [  #97 (line in Coconut source)
        block  #98 (line in Coconut source)
        for field in fields  #99 (line in Coconut source)
        for block in [_block(comments, post, indent, _coconut_where_width_0, field),]  #100 (line in Coconut source)
        if block.lines]  #101 (line in Coconut source)


    return [  #86 (line in Coconut source)
        line  #87 (line in Coconut source)
        for before, block in zip([None, *_coconut_where_blocks_0], _coconut_where_blocks_0)  #88 (line in Coconut source)
        for line in [  #89 (line in Coconut source)
            *(["",] if before is not None and (before.after or block.before) else []),  #90 (line in Coconut source)
            *block.lines]]  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rendered)  #80 (line in Coconut source)


def _indented(indent: str, lines: _coconut.typing.Iterable[str]) -> _coconut.typing.Sequence[str]:  #105 (line in Coconut source)
    return [indent + line if line else "" for line in lines]  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented)  #105 (line in Coconut source)


if TYPE_CHECKING:  #109 (line in Coconut source)
    def _commented(position: CommentPosition, lines: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #109 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #109 (line in Coconut source)
            if _coconut.isinstance(position, CommentBefore) or _coconut.isinstance(position, CommentAfter) or _coconut.isinstance(position, NoComment):  #109 (line in Coconut source)
                pass  #109 (line in Coconut source)
            else:  #109 (line in Coconut source)
                _coconut.match_must_be_total(position)  #109 (line in Coconut source)
        if _coconut.isinstance(position, CommentBefore):  #111 (line in Coconut source)
            _coconut_case_comments_0 = position.lines  #111 (line in Coconut source)
            return [*_coconut_case_comments_0, *lines]  #111 (line in Coconut source)
        if _coconut.isinstance(position, CommentAfter):  #112 (line in Coconut source)
            _coconut_case_comments_1 = position.lines  #112 (line in Coconut source)
            return [*lines, *_coconut_case_comments_1]  #112 (line in Coconut source)
        if _coconut.isinstance(position, NoComment):  #113 (line in Coconut source)
            return lines  #113 (line in Coconut source)


        raise _coconut.NotImplementedError  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    @_coconut_match_params('1 position, lines', {"position": 'CommentPosition', "lines": '_coconut.typing.Sequence[str]', "return": '_coconut.typing.Sequence[str]'})  #109 (line in Coconut source)
    def _commented(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #109 (line in Coconut source)
        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("lines" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("lines")  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, CommentBefore):  #111 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is CommentBefore and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, CommentBefore, 'CommentBefore', 1)  #111 (line in Coconut source)
                    _coconut_match_set_name_lines = _coconut_match_temp_1  #111 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_comments = _coconut_match_temp_2[0]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                comments = _coconut_match_set_name_comments  #111 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #111 (line in Coconut source)

                return [*comments, *lines]  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("lines" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("lines")  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, CommentAfter):  #112 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is CommentAfter and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, CommentAfter, 'CommentAfter', 1)  #112 (line in Coconut source)
                    _coconut_match_set_name_lines = _coconut_match_temp_4  #112 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_comments = _coconut_match_temp_5[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                comments = _coconut_match_set_name_comments  #112 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #112 (line in Coconut source)

                return [*lines, *comments]  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("lines" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #113 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("lines")  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, NoComment):  #113 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is NoComment and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, NoComment, 'NoComment', 0)  #113 (line in Coconut source)
                    _coconut_match_set_name_lines = _coconut_match_temp_7  #113 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #113 (line in Coconut source)

                return lines  #113 (line in Coconut source)



        if _coconut_match_check_0 is False:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _commented', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)




if TYPE_CHECKING:  #116 (line in Coconut source)
    def _has_comment(position: CommentPosition) -> bool:  #116 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #116 (line in Coconut source)
            if _coconut.isinstance(position, NoComment) or _coconut.isinstance(position, CommentBefore) or _coconut.isinstance(position, CommentAfter):  #116 (line in Coconut source)
                pass  #116 (line in Coconut source)
            else:  #116 (line in Coconut source)
                _coconut.match_must_be_total(position)  #116 (line in Coconut source)
        if _coconut.isinstance(position, NoComment):  #118 (line in Coconut source)
            return False  #118 (line in Coconut source)
        if _coconut.isinstance(position, CommentBefore):  #119 (line in Coconut source)
            _coconut_case_lines_0 = position.lines  #119 (line in Coconut source)
            return bool(_coconut_case_lines_0)  #119 (line in Coconut source)
        if _coconut.isinstance(position, CommentAfter):  #120 (line in Coconut source)
            _coconut_case_lines_1 = position.lines  #120 (line in Coconut source)
            return bool(_coconut_case_lines_1)  #120 (line in Coconut source)


        raise _coconut.NotImplementedError  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    @_coconut_match_params('1 position', {"position": 'CommentPosition', "return": 'bool'})  #116 (line in Coconut source)
    def _has_comment(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        if not _coconut_match_check_1:  #118 (line in Coconut source)
            if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, NoComment):  #118 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is NoComment and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, NoComment, 'NoComment', 0)  #118 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_1 = True  #118 (line in Coconut source)
            if _coconut_match_check_1:  #118 (line in Coconut source)

                return False  #118 (line in Coconut source)

        if not _coconut_match_check_1:  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, CommentBefore):  #119 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is CommentBefore and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, CommentBefore, 'CommentBefore', 1)  #119 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_lines = _coconut_match_temp_12[0]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #119 (line in Coconut source)

                return bool(lines)  #119 (line in Coconut source)

        if not _coconut_match_check_1:  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, CommentAfter):  #120 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is CommentAfter and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, CommentAfter, 'CommentAfter', 1)  #120 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_lines = _coconut_match_temp_14[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_1 = True  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #120 (line in Coconut source)

                return bool(lines)  #120 (line in Coconut source)



        if _coconut_match_check_1 is False:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _has_comment', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)




@_coconut_tco  #123 (line in Coconut source)
def _lines(s: str) -> _coconut.typing.Sequence[str]:  #123 (line in Coconut source)
    if s:  #123 (line in Coconut source)
        return _coconut_tail_call_of(s.removesuffix("\n").split)("\n")  #123 (line in Coconut source)
    return []  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #123 (line in Coconut source)


def _field_lines(  #126 (line in Coconut source)
    indent: str,  #127 (line in Coconut source)
    width: int,  #128 (line in Coconut source)
    name: str,  #129 (line in Coconut source)
    doc: Doc) -> (  #130 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Sequence[str], bool]):  #131 (line in Coconut source)
    """
    A field's lines, and whether it needs an empty one after it.
    """  #134 (line in Coconut source)
    narrow = _lines(  #135 (line in Coconut source)
        renderStyle(style._replace(lineLength=style.lineLength - width), doc))  #136 (line in Coconut source)
    if not narrow:  #138 (line in Coconut source)
        return ([f"{name}:",], False)  #139 (line in Coconut source)
    if len(narrow) == 1 and len(narrow[0]) < 60:  #140 (line in Coconut source)
        return ([f"{name}:".ljust(width + 2) + narrow[0],], False)  #141 (line in Coconut source)
    return ([f"{name}:", *_indented(indent, _lines(render(doc)))], True)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_lines)  #126 (line in Coconut source)


if TYPE_CHECKING:  #145 (line in Coconut source)
    def _block(comments: T.Any, post: T.Any, indent: str, width: int, field: AnyPrettyField[T.Any]) -> _Block:  #145 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #145 (line in Coconut source)
            if _coconut.isinstance(field, PrettyField) or _coconut.isinstance(field, PrettySection) or _coconut.isinstance(field, PrettyEmpty):  #145 (line in Coconut source)
                pass  #145 (line in Coconut source)
            else:  #145 (line in Coconut source)
                _coconut.match_must_be_total(field)  #145 (line in Coconut source)
        if _coconut.isinstance(field, PrettyField):  #153 (line in Coconut source)
            _coconut_case_ann_0 = field.ann  #153 (line in Coconut source)
            _coconut_case_name_0 = field.name  #153 (line in Coconut source)
            doc = field.doc  #153 (line in Coconut source)
            lines, after = _field_lines(indent, width, _coconut_case_name_0, doc)  #154 (line in Coconut source)
            return _Block(  #155 (line in Coconut source)
                _has_comment(comments(_coconut_case_ann_0)),  #156 (line in Coconut source)
                after,  #157 (line in Coconut source)
                _commented(comments(_coconut_case_ann_0), post(_coconut_case_ann_0, lines)))  #158 (line in Coconut source)
        if _coconut.isinstance(field, PrettySection):  #160 (line in Coconut source)
            _coconut_case_ann_1 = field.ann  #160 (line in Coconut source)
            _coconut_case_name_1 = field.name  #160 (line in Coconut source)
            args = field.args  #160 (line in Coconut source)
            fields = field.fields  #160 (line in Coconut source)
            header = render(hsep([text(_coconut_case_name_1), *args]))  #161 (line in Coconut source)
            return _Block(  #162 (line in Coconut source)
                True,  #163 (line in Coconut source)
                True, [  #164 (line in Coconut source)
                    *_commented(comments(_coconut_case_ann_1), post(_coconut_case_ann_1, [header,])),  #166 (line in Coconut source)
                    *_indented(indent, _rendered(comments, post, indent, fields))])  #167 (line in Coconut source)
        if _coconut.isinstance(field, PrettyEmpty):  #170 (line in Coconut source)
            return _Block(False, False, [])  #170 (line in Coconut source)


        raise _coconut.NotImplementedError  #145 (line in Coconut source)
else:  #145 (line in Coconut source)
    @_coconut_match_params('5 comments, post, indent, width, field', {"comments": 'T.Any', "post": 'T.Any', "indent": 'str', "width": 'int', "field": 'AnyPrettyField[T.Any]', "return": '_Block'})  #145 (line in Coconut source)
    def _block(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #145 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
        if not _coconut_match_check_2:  #153 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("comments" not in _coconut_match_kwargs) and ("post" not in _coconut_match_kwargs) and ("indent" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs):  #153 (line in Coconut source)
                _coconut_match_set_name_comments = _coconut_match_args[0]  #153 (line in Coconut source)
                _coconut_match_set_name_post = _coconut_match_args[1]  #153 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[2]  #153 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[3]  #153 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[4]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, PrettyField):  #153 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_15, PrettyField, 'PrettyField', 3)  #153 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #153 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_16[0]  #153 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_16[1]  #153 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_16[2]  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_2 = True  #153 (line in Coconut source)
            if _coconut_match_check_2:  #153 (line in Coconut source)
                comments = _coconut_match_set_name_comments  #153 (line in Coconut source)
                post = _coconut_match_set_name_post  #153 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #153 (line in Coconut source)
                width = _coconut_match_set_name_width  #153 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #153 (line in Coconut source)
                name = _coconut_match_set_name_name  #153 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #153 (line in Coconut source)

                lines, after = _field_lines(indent, width, name, doc)  #154 (line in Coconut source)
                return _Block(  #155 (line in Coconut source)
                    _has_comment(comments(ann)),  #156 (line in Coconut source)
                    after,  #157 (line in Coconut source)
                    _commented(comments(ann), post(ann, lines)))  #158 (line in Coconut source)

        if not _coconut_match_check_2:  #160 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("comments" not in _coconut_match_kwargs) and ("post" not in _coconut_match_kwargs) and ("indent" not in _coconut_match_kwargs):  #160 (line in Coconut source)
                _coconut_match_set_name_comments = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_set_name_post = _coconut_match_args[1]  #160 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[2]  #160 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[4]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, PrettySection):  #160 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, PrettySection, 'PrettySection', 4)  #160 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #160 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_18[0]  #160 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_18[1]  #160 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_18[2]  #160 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_18[3]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                comments = _coconut_match_set_name_comments  #160 (line in Coconut source)
                post = _coconut_match_set_name_post  #160 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #160 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #160 (line in Coconut source)
                name = _coconut_match_set_name_name  #160 (line in Coconut source)
                args = _coconut_match_set_name_args  #160 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #160 (line in Coconut source)

                header = render(hsep([text(name), *args]))  #161 (line in Coconut source)
                return _Block(  #162 (line in Coconut source)
                    True,  #163 (line in Coconut source)
                    True, [  #164 (line in Coconut source)
                        *_commented(comments(ann), post(ann, [header,])),  #166 (line in Coconut source)
                        *_indented(indent, _rendered(comments, post, indent, fields))])  #167 (line in Coconut source)

        if not _coconut_match_check_2:  #170 (line in Coconut source)
            if _coconut_match_args_len == 5:  #170 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[4]  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, PrettyEmpty):  #170 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, PrettyEmpty, 'PrettyEmpty', 0)  #170 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_2 = True  #170 (line in Coconut source)
            if _coconut_match_check_2:  #170 (line in Coconut source)

                return _Block(False, False, [])  #170 (line in Coconut source)



        if _coconut_match_check_2 is False:  #145 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _block', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)




if TYPE_CHECKING:  #173 (line in Coconut source)
    def _from_parsec(on_field: _coconut.typing.Callable[[str, _coconut.typing.Sequence[FieldLine[T.Any]]], T.Any], on_args: _coconut.typing.Callable[[str, _coconut.typing.Sequence[SectionArg[T.Any]]], T.Any], field: AnyField[T.Any]) -> T.Any:  #173 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #173 (line in Coconut source)
            if _coconut.isinstance(field, _coconut.unhandled_data_type(Field, 2)[0] or Field) and _coconut.isinstance(field, _coconut.unhandled_data_type(Section, 3)[0] or Section):  #173 (line in Coconut source)
                pass  #173 (line in Coconut source)
            elif _coconut.isinstance(field, _coconut.unhandled_data_type(Field, 2)[0] or Field):  #173 (line in Coconut source)
                _coconut.match_unhandled(field)  #173 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(field))[0]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Name, 2)[0] or Name):  #173 (line in Coconut source)
                    pass  #173 (line in Coconut source)
                else:  #173 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #173 (line in Coconut source)
            elif _coconut.isinstance(field, _coconut.unhandled_data_type(Section, 3)[0] or Section):  #173 (line in Coconut source)
                _coconut.match_unhandled(field)  #173 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Section)(field))[0]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Name, 2)[0] or Name):  #173 (line in Coconut source)
                    pass  #173 (line in Coconut source)
                else:  #173 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #173 (line in Coconut source)
            else:  #173 (line in Coconut source)
                _coconut.match_must_be_total(field)  #173 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Name, 'Name', 2)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Section, 'Section', 3)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Name, 'Name', 2)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        if _coconut.isinstance(field, Field) and _coconut.bool():  #179 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(field))[0]  #179 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Name)  #179 (line in Coconut source)
            _coconut_case_ann_2 = _coconut.data_fields_tuple(_coconut.fields_of(Name)(_coconut_case_item_0))[0]  #179 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(Name)(_coconut_case_item_0))[1]  #179 (line in Coconut source)
            lines = _coconut.data_fields_tuple(_coconut.fields_of(Field)(field))[1]  #179 (line in Coconut source)
            return ((fmap)(_coconut_partial(PrettyField, _coconut_case_ann_2, _coconut_case_name_2), on_field(_coconut_case_name_2, lines)))  #180 (line in Coconut source)
        if _coconut.isinstance(field, Section) and _coconut.bool():  #182 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Section)(field))[0]  #182 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Name)  #182 (line in Coconut source)
            _coconut_case_ann_3 = _coconut.data_fields_tuple(_coconut.fields_of(Name)(_coconut_case_item_1))[0]  #182 (line in Coconut source)
            _coconut_case_name_3 = _coconut.data_fields_tuple(_coconut.fields_of(Name)(_coconut_case_item_1))[1]  #182 (line in Coconut source)
            args = _coconut.data_fields_tuple(_coconut.fields_of(Section)(field))[1]  #182 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(Section)(field))[2]  #182 (line in Coconut source)
            return ((fmap)(lambda parts: PrettySection(_coconut_case_ann_3, _coconut_case_name_3, parts[0], parts[1]),  #190 (line in Coconut source)
                traverse(  #183 (line in Coconut source)
                    call, [  #184 (line in Coconut source)
                        lambda: on_args(_coconut_case_name_3, args),  #186 (line in Coconut source)
                        lambda: genericFromParsecFields(on_field, on_args, fields)])))  #187 (line in Coconut source)


        raise _coconut.NotImplementedError  #173 (line in Coconut source)
else:  #173 (line in Coconut source)
    @_coconut_match_params('3 on_field, on_args, field', {"on_field": '_coconut.typing.Callable[[str, _coconut.typing.Sequence[FieldLine[T.Any]]], T.Any]', "on_args": '_coconut.typing.Callable[[str, _coconut.typing.Sequence[SectionArg[T.Any]]], T.Any]', "field": 'AnyField[T.Any]', "return": 'T.Any'})  #173 (line in Coconut source)
    def _from_parsec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #173 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #173 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #173 (line in Coconut source)
        if not TYPE_CHECKING:  #173 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_sentinel  #173 (line in Coconut source)
        if not _coconut_match_check_3:  #179 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_field" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                _coconut_match_set_name_on_field = _coconut_match_args[0]  #179 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2]  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #179 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Field, 'Field', 2)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #179 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23[0]  #179 (line in Coconut source)
                        _coconut_match_set_name_lines = _coconut_match_temp_23[1]  #179 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_24, Name if TYPE_CHECKING or _coconut_type(Name) is _coconut_type else _coconut_checkable(Name)):  #179 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_24, Name, 'Name', 2)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #179 (line in Coconut source)
                                _coconut_match_set_name_ann = _coconut_match_temp_21[0]  #179 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_21[1]  #179 (line in Coconut source)
                                if not _coconut_match_kwargs:  #179 (line in Coconut source)
                                    _coconut_match_check_3 = True  #179 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #179 (line in Coconut source)
                                _coconut_match_check_3 = None  #179 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_24, Name, 'Name', 2, ())  #179 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #179 (line in Coconut source)
                        _coconut_match_check_3 = None  #179 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_22, Field, 'Field', 2, ())  #179 (line in Coconut source)
            if _coconut_match_check_3:  #179 (line in Coconut source)
                on_field = _coconut_match_set_name_on_field  #179 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #179 (line in Coconut source)
                name = _coconut_match_set_name_name  #179 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #179 (line in Coconut source)

                return ((fmap)(_coconut_partial(PrettyField, ann, name), on_field(name, lines)))  #180 (line in Coconut source)

        if not _coconut_match_check_3:  #182 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_field" not in _coconut_match_kwargs) and ("on_args" not in _coconut_match_kwargs):  #182 (line in Coconut source)
                _coconut_match_set_name_on_field = _coconut_match_args[0]  #182 (line in Coconut source)
                _coconut_match_set_name_on_args = _coconut_match_args[1]  #182 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #182 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Section if TYPE_CHECKING or _coconut_type(Section) is _coconut_type else _coconut_checkable(Section)):  #182 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Section, 'Section', 3)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #182 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26[0]  #182 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_26[1]  #182 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_26[2]  #182 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_21 is _coconut_match_temp_27 or _coconut.isinstance(_coconut_match_temp_27, Name if TYPE_CHECKING or _coconut_type(Name) is _coconut_type else _coconut_checkable(Name))):  #182 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Name, 'Name', 2) if TYPE_CHECKING or _coconut_match_temp_21 is not _coconut_match_temp_27 else _coconut_match_temp_27  # type: _coconut_matched_fields  #182 (line in Coconut source)
                            if _coconut_match_temp_28 is not None:  #182 (line in Coconut source)
                                _coconut_match_set_name_ann = _coconut_match_temp_28[0]  #182 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_28[1]  #182 (line in Coconut source)
                                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                                    _coconut_match_check_3 = True  #182 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #182 (line in Coconut source)
                                _coconut_match_check_3 = None  #182 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_27, Name, 'Name', 2, ())  #182 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #182 (line in Coconut source)
                        _coconut_match_check_3 = None  #182 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_25, Section, 'Section', 3, ())  #182 (line in Coconut source)
            if _coconut_match_check_3:  #182 (line in Coconut source)
                on_field = _coconut_match_set_name_on_field  #182 (line in Coconut source)
                on_args = _coconut_match_set_name_on_args  #182 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #182 (line in Coconut source)
                name = _coconut_match_set_name_name  #182 (line in Coconut source)
                args = _coconut_match_set_name_args  #182 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #182 (line in Coconut source)

                return ((fmap)(lambda parts: PrettySection(ann, name, parts[0], parts[1]),  #190 (line in Coconut source)
                    traverse(  #183 (line in Coconut source)
                        call, [  #184 (line in Coconut source)
                            lambda: on_args(name, args),  #186 (line in Coconut source)
                            lambda: genericFromParsecFields(on_field, on_args, fields)])))  #187 (line in Coconut source)



        if not _coconut_match_check_3:  #173 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_parsec', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #173 (line in Coconut source)




@_coconut_tco  #194 (line in Coconut source)
def genericFromParsecFields(  #194 (line in Coconut source)
    on_field: _coconut.typing.Callable[[str, _coconut.typing.Sequence[FieldLine[T.Any]]], T.Any],  #195 (line in Coconut source)
    on_args: _coconut.typing.Callable[[str, _coconut.typing.Sequence[SectionArg[T.Any]]], T.Any],  #196 (line in Coconut source)
    fields: _coconut.typing.Sequence[AnyField[T.Any]]  #197 (line in Coconut source)
    ) -> T.Any:  #198 (line in Coconut source)
    """
    genericFromParsecFields :: Applicative f => (FieldName -> [FieldLine ann] -> f Doc)
        -> (FieldName -> [SectionArg ann] -> f [Doc]) -> [Field ann] -> f [PrettyField ann]
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(_coconut_partial(_from_parsec, on_field, on_args), fields)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericFromParsecFields)  #194 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def prettyFieldLines(_name: str, lines: _coconut.typing.Sequence[FieldLine[T.Any]]) -> Doc:  #206 (line in Coconut source)
    """
    prettyFieldLines :: FieldName -> [FieldLine ann] -> Doc
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(vcat)([text(line.line) for line in lines])  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyFieldLines)  #206 (line in Coconut source)


def prettySectionArgs(_name: str, args: _coconut.typing.Sequence[SectionArg[T.Any]]) -> _coconut.typing.Sequence[Doc]:  #213 (line in Coconut source)
    """
    prettySectionArgs :: FieldName -> [SectionArg ann] -> [Doc]
    """  #216 (line in Coconut source)
    return [text(a.arg) if (isinstance)(a, SecArgOther) else showToken(a.arg) for a in args]  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettySectionArgs)  #213 (line in Coconut source)


if TYPE_CHECKING:  #220 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #220 (line in Coconut source)
    def _plain(field: AnyField[_coconut_typevar_A_3]) -> AnyPrettyField[_coconut_typevar_A_3]:  #220 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #220 (line in Coconut source)
            if _coconut.isinstance(field, _coconut.unhandled_data_type(Field, 2)[0] or Field) and _coconut.isinstance(field, _coconut.unhandled_data_type(Section, 3)[0] or Section):  #220 (line in Coconut source)
                pass  #220 (line in Coconut source)
            elif _coconut.isinstance(field, _coconut.unhandled_data_type(Field, 2)[0] or Field):  #220 (line in Coconut source)
                _coconut.match_unhandled(field)  #220 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(field))[0]  #220 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Name, 2)[0] or Name):  #220 (line in Coconut source)
                    pass  #220 (line in Coconut source)
                else:  #220 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #220 (line in Coconut source)
            elif _coconut.isinstance(field, _coconut.unhandled_data_type(Section, 3)[0] or Section):  #220 (line in Coconut source)
                _coconut.match_unhandled(field)  #220 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = _coconut.data_fields_tuple(_coconut.fields_of(Section)(field))[0]  #220 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Name, 2)[0] or Name):  #220 (line in Coconut source)
                    pass  #220 (line in Coconut source)
                else:  #220 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #220 (line in Coconut source)
            else:  #220 (line in Coconut source)
                _coconut.match_must_be_total(field)  #220 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #222 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Name, 'Name', 2)  # type: _coconut_matched_fields  #222 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Section, 'Section', 3)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Name, 'Name', 2)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        if _coconut.isinstance(field, Field) and _coconut.bool():  #222 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(field))[0]  #222 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Name)  #222 (line in Coconut source)
            _coconut_case_ann_4 = _coconut.data_fields_tuple(_coconut.fields_of(Name)(_coconut_case_item_2))[0]  #222 (line in Coconut source)
            _coconut_case_name_4 = _coconut.data_fields_tuple(_coconut.fields_of(Name)(_coconut_case_item_2))[1]  #222 (line in Coconut source)
            lines = _coconut.data_fields_tuple(_coconut.fields_of(Field)(field))[1]  #222 (line in Coconut source)
            return (PrettyField(_coconut_case_ann_4, _coconut_case_name_4, prettyFieldLines(_coconut_case_name_4, lines)))  #223 (line in Coconut source)
        if _coconut.isinstance(field, Section) and _coconut.bool():  #225 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Section)(field))[0]  #225 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Name)  #225 (line in Coconut source)
            _coconut_case_ann_5 = _coconut.data_fields_tuple(_coconut.fields_of(Name)(_coconut_case_item_3))[0]  #225 (line in Coconut source)
            _coconut_case_name_5 = _coconut.data_fields_tuple(_coconut.fields_of(Name)(_coconut_case_item_3))[1]  #225 (line in Coconut source)
            args = _coconut.data_fields_tuple(_coconut.fields_of(Section)(field))[1]  #225 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(Section)(field))[2]  #225 (line in Coconut source)
            return (PrettySection(_coconut_case_ann_5, _coconut_case_name_5, prettySectionArgs(_coconut_case_name_5, args), fromParsecFields(fields)))  #226 (line in Coconut source)


        raise _coconut.NotImplementedError  #220 (line in Coconut source)
else:  #220 (line in Coconut source)
    @_coconut_match_params('1 field')  #220 (line in Coconut source)
    def _plain(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #220 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
        if not TYPE_CHECKING:  #220 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_sentinel  #220 (line in Coconut source)
        if not _coconut_match_check_4:  #222 (line in Coconut source)
            if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #222 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Field, 'Field', 2)  # type: _coconut_matched_fields  #222 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #222 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_31[0]  #222 (line in Coconut source)
                        _coconut_match_set_name_lines = _coconut_match_temp_31[1]  #222 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_32, Name if TYPE_CHECKING or _coconut_type(Name) is _coconut_type else _coconut_checkable(Name)):  #222 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_32, Name, 'Name', 2)  # type: _coconut_matched_fields  #222 (line in Coconut source)
                            if _coconut_match_temp_29 is not None:  #222 (line in Coconut source)
                                _coconut_match_set_name_ann = _coconut_match_temp_29[0]  #222 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_29[1]  #222 (line in Coconut source)
                                if not _coconut_match_kwargs:  #222 (line in Coconut source)
                                    _coconut_match_check_4 = True  #222 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #222 (line in Coconut source)
                                _coconut_match_check_4 = None  #222 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_32, Name, 'Name', 2, ())  #222 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #222 (line in Coconut source)
                        _coconut_match_check_4 = None  #222 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_30, Field, 'Field', 2, ())  #222 (line in Coconut source)
            if _coconut_match_check_4:  #222 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #222 (line in Coconut source)
                name = _coconut_match_set_name_name  #222 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #222 (line in Coconut source)

                return (PrettyField(ann, name, prettyFieldLines(name, lines)))  #223 (line in Coconut source)

        if not _coconut_match_check_4:  #225 (line in Coconut source)
            if _coconut_match_args_len == 1:  #225 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Section if TYPE_CHECKING or _coconut_type(Section) is _coconut_type else _coconut_checkable(Section)):  #225 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Section, 'Section', 3)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #225 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34[0]  #225 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_34[1]  #225 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_34[2]  #225 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_29 is _coconut_match_temp_35 or _coconut.isinstance(_coconut_match_temp_35, Name if TYPE_CHECKING or _coconut_type(Name) is _coconut_type else _coconut_checkable(Name))):  #225 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Name, 'Name', 2) if TYPE_CHECKING or _coconut_match_temp_29 is not _coconut_match_temp_35 else _coconut_match_temp_35  # type: _coconut_matched_fields  #225 (line in Coconut source)
                            if _coconut_match_temp_36 is not None:  #225 (line in Coconut source)
                                _coconut_match_set_name_ann = _coconut_match_temp_36[0]  #225 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_36[1]  #225 (line in Coconut source)
                                if not _coconut_match_kwargs:  #225 (line in Coconut source)
                                    _coconut_match_check_4 = True  #225 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #225 (line in Coconut source)
                                _coconut_match_check_4 = None  #225 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_35, Name, 'Name', 2, ())  #225 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #225 (line in Coconut source)
                        _coconut_match_check_4 = None  #225 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_33, Section, 'Section', 3, ())  #225 (line in Coconut source)
            if _coconut_match_check_4:  #225 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #225 (line in Coconut source)
                name = _coconut_match_set_name_name  #225 (line in Coconut source)
                args = _coconut_match_set_name_args  #225 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #225 (line in Coconut source)

                return (PrettySection(ann, name, prettySectionArgs(name, args), fromParsecFields(fields)))  #226 (line in Coconut source)



        if not _coconut_match_check_4:  #220 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plain[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_1)  #220 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #230 (line in Coconut source)

def fromParsecFields(fields: _coconut.typing.Sequence[AnyField[_coconut_typevar_A_4]]) -> _coconut.typing.Sequence[AnyPrettyField[_coconut_typevar_A_4]]:  #230 (line in Coconut source)
    """
    fromParsecFields :: [Field ann] -> [PrettyField ann]
    -- as they were read
    """  #234 (line in Coconut source)
    return [_plain(field) for field in fields]  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromParsecFields)  #230 (line in Coconut source)


__all__ = [  #238 (line in Coconut source)
    "AnyPrettyField",  #239 (line in Coconut source)
    "CommentAfter",  #240 (line in Coconut source)
    "CommentBefore",  #241 (line in Coconut source)
    "CommentPosition",  #242 (line in Coconut source)
    "fromParsecFields",  #243 (line in Coconut source)
    "genericFromParsecFields",  #244 (line in Coconut source)
    "NoComment",  #245 (line in Coconut source)
    "PrettyEmpty",  #246 (line in Coconut source)
    "PrettyField",  #247 (line in Coconut source)
    "prettyFieldLines",  #248 (line in Coconut source)
    "PrettySection",  #249 (line in Coconut source)
    "prettySectionArgs",  #250 (line in Coconut source)
    "showFields",  #251 (line in Coconut source)
    "showFields_"]  #252 (line in Coconut source)
