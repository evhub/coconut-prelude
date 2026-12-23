#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x39e8f8fa

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Toml/Parser/Validate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Parser.Validate (the tomland package): putting the parts of a document
together, and finding the names that are there twice.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.foldable import traverse  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Data.Tree import Tree  #11 (line in Coconut source)
from prelude.Toml.Parser.Item import InlineTable  #12 (line in Coconut source)
from prelude.Toml.Parser.Item import InlineTableArray  #12 (line in Coconut source)
from prelude.Toml.Parser.Item import KeyVal  #12 (line in Coconut source)
from prelude.Toml.Parser.Item import Table  #12 (line in Coconut source)
from prelude.Toml.Parser.Item import TableArrayName  #12 (line in Coconut source)
from prelude.Toml.Parser.Item import TableName  #12 (line in Coconut source)
from prelude.Toml.Parser.Item import TomlItem  #12 (line in Coconut source)
from prelude.Toml.Parser.Item import setTableName  #12 (line in Coconut source)
from prelude.Toml.Type.Key import FstIsPref  #15 (line in Coconut source)
from prelude.Toml.Type.Key import Key  #15 (line in Coconut source)
from prelude.Toml.Type.Key import keysDiff  #15 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import lookup  #16 (line in Coconut source)
from prelude.Toml.Type.TOML import TOML  #17 (line in Coconut source)
from prelude.Toml.Type.TOML import Part  #17 (line in Coconut source)
from prelude.Toml.Type.TOML import byFirstPiece  #17 (line in Coconut source)
from prelude.Toml.Type.TOML import insertKeyVal  #17 (line in Coconut source)
from prelude.Toml.Type.TOML import insertTable  #17 (line in Coconut source)
from prelude.Toml.Type.TOML import insertTableArrays  #17 (line in Coconut source)
from prelude.Toml.Type.TOML import parts  #17 (line in Coconut source)
from prelude.Toml.Type.Value import Value  #18 (line in Coconut source)


class _coconut_union_ValidationError(_coconut.union_base):  #21 (line in Coconut source)
    """
    data ValidationError = DuplicateKey Key | DuplicateTable Key | SameNameKeyTable Key | SameNameTableArray Key
    """  #24 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DuplicateKey], _coconut.typing.Type[DuplicateTable], _coconut.typing.Type[SameNameKeyTable], _coconut.typing.Type[SameNameTableArray]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ValidationError]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('DuplicateKey', 'DuplicateTable', 'SameNameKeyTable', 'SameNameTableArray')  #21 (line in Coconut source)

    def __str__(self: ValidationError) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #31 (line in Coconut source)
        return f'{type(self).__name__} {".".join(self.key.unKey)}'  #31 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #21 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ValidationError'))(_coconut_union_ValidationError)  #21 (line in Coconut source)
class DuplicateKey(_coconut_union_ValidationError, _coconut.typing.NamedTuple("DuplicateKey", [("key", 'Key')]), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('key',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        key: Key  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #25 (line in Coconut source)
class DuplicateTable(_coconut_union_ValidationError, _coconut.typing.NamedTuple("DuplicateTable", [("key", 'Key')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('key',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        key: Key  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #26 (line in Coconut source)
class SameNameKeyTable(_coconut_union_ValidationError, _coconut.typing.NamedTuple("SameNameKeyTable", [("key", 'Key')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('key',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        key: Key  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #27 (line in Coconut source)
class SameNameTableArray(_coconut_union_ValidationError, _coconut.typing.NamedTuple("SameNameTableArray", [("key", 'Key')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('key',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        key: Key  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #28 (line in Coconut source)

if TYPE_CHECKING:  #21 (line in Coconut source)
    ValidationError = DuplicateKey | DuplicateTable | SameNameKeyTable | SameNameTableArray  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_ValidationError.__union_variants__ = (DuplicateKey, DuplicateTable, SameNameKeyTable, SameNameTableArray)  #21 (line in Coconut source)
    _coconut_union_ValidationError.__union__ = _coconut_union_ValidationError  #21 (line in Coconut source)
    ValidationError = _coconut_union_ValidationError  #21 (line in Coconut source)

@_coconut_tco  #34 (line in Coconut source)
def validateItems(items: _coconut.typing.Iterable[TomlItem]) -> Either[ValidationError, TOML]:  #34 (line in Coconut source)
    """
    validateItems :: [TomlItem] -> Either ValidationError TOML
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of((bind))(validateItemForest(groupItems(items)),  #38 (line in Coconut source)
        (lambda toml: Left(error) if (error := next(iter(_conflicts((), parts(toml))), None)) is not None else Right(toml)))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateItems)  #34 (line in Coconut source)


def groupItems(items: _coconut.typing.Iterable[TomlItem]) -> T.List[Tree[TomlItem]]:  #43 (line in Coconut source)
    """
    groupItems :: [TomlItem] -> Forest TomlItem
    -- with what's in each table under it
    """  #47 (line in Coconut source)
    return groupWithParent(nothing, items)[0]  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupItems)  #43 (line in Coconut source)


def groupWithParent(parent: Maybe[Key], items: _coconut.typing.Iterable[TomlItem]) -> (_coconut.typing.Tuple[T.List[Tree[TomlItem]], T.List[TomlItem]]):  #51 (line in Coconut source)
    """
    groupWithParent :: Maybe Key -> [TomlItem] -> (Forest TomlItem, [TomlItem])
    -- those in the parent table, and the rest
    """  #55 (line in Coconut source)
    _coconut_where_all_items_0 = list(items)  #57 (line in Coconut source)
    _coconut_where_forest_0, _coconut_where_end_0 = _grouped(parent, _coconut_where_all_items_0, 0)  #58 (line in Coconut source)


    return (_coconut_where_forest_0, _coconut_where_all_items_0[_coconut_where_end_0:])  #56 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupWithParent)  #51 (line in Coconut source)


def _grouped(parent: Maybe[Key], items: T.List[TomlItem], start: int) -> (_coconut.typing.Tuple[T.List[Tree[TomlItem]], int]):  #61 (line in Coconut source)
    _coconut_where_nodes_0 = (list)(unfold(_coconut_partial(_next_node, parent, items), start))  #63 (line in Coconut source)


    return ([node for node, _ in _coconut_where_nodes_0], _coconut_where_nodes_0[-1][1] if _coconut_where_nodes_0 else start)  #62 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grouped)  #61 (line in Coconut source)


def _next_node(parent: Maybe[Key], items: T.List[TomlItem], i: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[Tree[TomlItem], int]), int])]:  #66 (line in Coconut source)
    """The item at i, and the index after everything in it, or None if it isn't in the parent."""  #67 (line in Coconut source)
    if i >= len(items):  #68 (line in Coconut source)
        return None  #69 (line in Coconut source)
    name = _name_in(parent, items[i])  #70 (line in Coconut source)
    if name is None:  #71 (line in Coconut source)
        return None  #72 (line in Coconut source)
    children, end = (  #73 (line in Coconut source)
        _grouped(Just(items[i].key), items, i + 1) if (isinstance)(items[i], (TableName, TableArrayName))  #74 (line in Coconut source)
        else ([], i + 1))  #75 (line in Coconut source)
    return ((Tree(setTableName(name, items[i]), children), end), end)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_node)  #66 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    def _name_in(parent: Maybe[Key], item: TomlItem) -> _coconut.typing.Optional[Key]:  #80 (line in Coconut source)
        """An item's name in the parent table, or None if it isn't in it."""  #80 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        if _coconut.isinstance(parent, Just) and _coconut.bool():  #83 (line in Coconut source)
            _coconut_case_item_0 = _coconut_sentinel  #83 (line in Coconut source)
            _coconut_case_parent_0 = _coconut.fields_of(Just)(parent)[0]  #83 (line in Coconut source)
            _coconut_match_to_0 = keysDiff(_coconut_case_parent_0, _coconut_case_item_0.key)  #84 (line in Coconut source)
            _coconut_match_check_0 = False  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #84 (line in Coconut source)
                rest = _coconut_sentinel  #84 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_to_0, FstIsPref):  #84 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, FstIsPref, 'FstIsPref', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #84 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_0[0]  #84 (line in Coconut source)
                    _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                return rest  #85 (line in Coconut source)
            return None  #86 (line in Coconut source)
        return item.key  #87 (line in Coconut source)


else:  #80 (line in Coconut source)
    @_coconut_match_params('1 parent, item', {"parent": 'Maybe[Key]', "item": 'TomlItem', "return": '_coconut.typing.Optional[Key]'})  #80 (line in Coconut source)
    def _name_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
        """An item's name in the parent table, or None if it isn't in it."""  #80 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #80 (line in Coconut source)
        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("item" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("item")  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Just):  #83 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_parent = _coconut_match_temp_3[0]  #83 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_2, (TableName, TableArrayName)):  #83 (line in Coconut source)
                            _coconut_match_set_name_item = _coconut_match_temp_2  #83 (line in Coconut source)
                            if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                parent = _coconut_match_set_name_parent  #83 (line in Coconut source)
                item = _coconut_match_set_name_item  #83 (line in Coconut source)

                _coconut_match_to_0 = keysDiff(parent, item.key)  #84 (line in Coconut source)
                _coconut_match_check_0 = False  #84 (line in Coconut source)
                if TYPE_CHECKING:  #84 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #84 (line in Coconut source)
                    rest = _coconut_sentinel  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_to_0, FstIsPref):  #84 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, FstIsPref, 'FstIsPref', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    if _coconut_match_temp_0 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_0[0]  #84 (line in Coconut source)
                        _coconut_match_check_0 = True  #84 (line in Coconut source)
                if _coconut_match_check_0:  #84 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #84 (line in Coconut source)
                if _coconut_match_check_0:  #84 (line in Coconut source)
                    return rest  #85 (line in Coconut source)
                return None  #86 (line in Coconut source)

        if not _coconut_match_check_1:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("item" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("item")  #87 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_temp_4  #87 (line in Coconut source)
                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                    _coconut_match_check_1 = True  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)
                item = _coconut_match_set_name_item  #87 (line in Coconut source)

                return item.key  #87 (line in Coconut source)



        if _coconut_match_check_1 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _name_in:', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)




def validateItemForest(forest: _coconut.typing.Iterable[Tree[TomlItem]]) -> Either[ValidationError, TOML]:  #90 (line in Coconut source)
    """
    validateItemForest :: Forest TomlItem -> Either ValidationError TOML
    """  #93 (line in Coconut source)
    return reduce(  #94 (line in Coconut source)
        lambda done, node: (bind)(done, (_coconut_complex_partial(_added, {1: node.rootLabel, 2: node.subForest}, 3, ()))),  #95 (line in Coconut source)
        forest,  #96 (line in Coconut source)
        T.cast(Either[ValidationError, TOML], Right(TOML())))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateItemForest)  #90 (line in Coconut source)


if TYPE_CHECKING:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def _added(toml: TOML, item: TomlItem, children: T.List[Tree[TomlItem]]) -> Either[ValidationError, TOML]:  #101 (line in Coconut source)
        """toml with an item in it, and what's in that."""  #101 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, KeyVal, 'KeyVal', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, KeyVal, 'KeyVal', 2)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, KeyVal, 'KeyVal', 2)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, InlineTableArray, 'InlineTableArray', 2)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, InlineTableArray, 'InlineTableArray', 2)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, TableArrayName, 'TableArrayName', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, InlineTable, 'InlineTable', 2)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, TableName, 'TableName', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        if _coconut.bool():  #104 (line in Coconut source)
            _coconut_case_item_1 = _coconut_sentinel  #104 (line in Coconut source)
            if _array_above(_coconut_case_item_1.key.unKey, toml):  #104 (line in Coconut source)
                return _added_below(toml, _coconut_case_item_1, children)  #105 (line in Coconut source)
        if _coconut.isinstance(item, KeyVal):  #106 (line in Coconut source)
            _coconut_case_toml_0 = _coconut_sentinel  #106 (line in Coconut source)
            _coconut_case_k_0 = _coconut.fields_of(KeyVal)(item)[0]  #106 (line in Coconut source)
            if _coconut_case_k_0 in _coconut_case_toml_0.tomlPairs:  #106 (line in Coconut source)
                return Left(DuplicateKey(_coconut_case_k_0))  #106 (line in Coconut source)
        if _coconut.isinstance(item, KeyVal):  #107 (line in Coconut source)
            _coconut_case_toml_1 = _coconut_case_k_1 = _coconut_sentinel  #107 (line in Coconut source)
            if _is_table(_coconut_case_k_1, _coconut_case_toml_1):  #107 (line in Coconut source)
                return Left(SameNameKeyTable(_coconut_case_k_1))  #107 (line in Coconut source)
        if _coconut.isinstance(item, KeyVal):  #108 (line in Coconut source)
            _coconut_case_toml_2 = _coconut_case_k_2 = _coconut_sentinel  #108 (line in Coconut source)
            v = _coconut.fields_of(KeyVal)(item)[1]  #108 (line in Coconut source)
            return Right(insertKeyVal(_coconut_case_k_2, v, _coconut_case_toml_2))  #108 (line in Coconut source)
        if _coconut.bool():  #109 (line in Coconut source)
            _coconut_case_toml_3 = _coconut_case_item_2 = _coconut_sentinel  #109 (line in Coconut source)
            if _is_table(_coconut_case_item_2.key, _coconut_case_toml_3):  #109 (line in Coconut source)
                return Left(SameNameTableArray(_coconut_case_item_2.key))  #110 (line in Coconut source)
        _coconut_case_toml_4 = _coconut_case_item_3 = _coconut_sentinel  #111 (line in Coconut source)
        if _coconut_case_item_3.key in _coconut_case_toml_4.tomlPairs:  #111 (line in Coconut source)
            return Left(SameNameKeyTable(_coconut_case_item_3.key))  #111 (line in Coconut source)
        if _coconut.isinstance(item, InlineTableArray):  #112 (line in Coconut source)
            _coconut_case_toml_5 = _coconut_case_k_3 = _coconut_sentinel  #112 (line in Coconut source)
            if _coconut_case_k_3 in _coconut_case_toml_5.tomlTableArrays:  #112 (line in Coconut source)
                return Left(DuplicateTable(_coconut_case_k_3))  #112 (line in Coconut source)
        if _coconut.isinstance(item, InlineTableArray):  #113 (line in Coconut source)
            _coconut_case_toml_6 = _coconut_case_k_4 = _coconut_sentinel  #113 (line in Coconut source)
            tables = _coconut.fields_of(InlineTableArray)(item)[1]  #113 (line in Coconut source)
            return (fmap)(_coconut_complex_partial(insertTableArrays, {0: _coconut_case_k_4, 2: _coconut_case_toml_6}, 3, ()), asTypeOf(traverse(_inline, tables), Right([])))  #114 (line in Coconut source)
        if _coconut.isinstance(item, TableArrayName):  #115 (line in Coconut source)
            _coconut_case_toml_7 = _coconut_case_k_5 = _coconut_sentinel  #115 (line in Coconut source)
            return (fmap)(  #116 (line in Coconut source)
                lambda table: insertTableArrays(_coconut_case_k_5, (*_coconut_case_toml_7.tomlTableArrays.get(_coconut_case_k_5, ()), table), _coconut_case_toml_7),  #117 (line in Coconut source)
                validateItemForest(children))  #116 (line in Coconut source)
        _coconut_case_toml_8 = _coconut_case_item_4 = _coconut_sentinel  #119 (line in Coconut source)
        if _coconut_case_item_4.key in _coconut_case_toml_8.tomlTableArrays:  #119 (line in Coconut source)
            return Left(SameNameTableArray(_coconut_case_item_4.key))  #119 (line in Coconut source)
        _coconut_case_toml_9 = _coconut_case_item_5 = _coconut_sentinel  #120 (line in Coconut source)
        if _is_table(_coconut_case_item_5.key, _coconut_case_toml_9):  #120 (line in Coconut source)
            return Left(DuplicateTable(_coconut_case_item_5.key))  #120 (line in Coconut source)
        if _coconut.isinstance(item, InlineTable):  #121 (line in Coconut source)
            _coconut_case_toml_10 = _coconut_case_k_6 = _coconut_sentinel  #121 (line in Coconut source)
            _coconut_case_table_0 = _coconut.fields_of(InlineTable)(item)[1]  #121 (line in Coconut source)
            return (fmap)(_coconut_complex_partial(insertTable, {0: _coconut_case_k_6, 2: _coconut_case_toml_10}, 3, ()), _inline(_coconut_case_table_0))  #121 (line in Coconut source)
        if _coconut.isinstance(item, TableName):  #122 (line in Coconut source)
            _coconut_case_toml_11 = _coconut_case_k_7 = _coconut_sentinel  #122 (line in Coconut source)
            return (fmap)(_coconut_complex_partial(insertTable, {0: _coconut_case_k_7, 2: _coconut_case_toml_11}, 3, ()), validateItemForest(children))  #122 (line in Coconut source)


        raise _coconut.NotImplementedError  #101 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(toml: TOML, item: TomlItem, children: T.List[Tree[TomlItem]]) -> None:  #101 (line in Coconut source)
        if _coconut.isinstance(item, _coconut.unhandled_data_type(KeyVal, 2)[0] or KeyVal) or _coconut.isinstance(item, _coconut.unhandled_data_type(InlineTableArray, 2)[0] or InlineTableArray) or _coconut.isinstance(item, _coconut.unhandled_data_type(TableArrayName, 1)[0] or TableArrayName) or _coconut.isinstance(item, _coconut.unhandled_data_type(InlineTable, 2)[0] or InlineTable) or _coconut.isinstance(item, _coconut.unhandled_data_type(TableName, 1)[0] or TableName):  #101 (line in Coconut source)
            pass  #101 (line in Coconut source)
        else:  #101 (line in Coconut source)
            _coconut.match_must_be_total(item)  #101 (line in Coconut source)

else:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    @_coconut_match_params('0 toml, item, children', {"toml": 'TOML', "item": 'TomlItem', "children": 'T.List[Tree[TomlItem]]', "return": 'Either[ValidationError, TOML]'})  #102 (line in Coconut source)
    def _added(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
        """toml with an item in it, and what's in that."""  #101 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #101 (line in Coconut source)
        if not _coconut_match_check_2:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("toml" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("item" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("children" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("toml")  #104 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("item")  #104 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("children")  #104 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_temp_5  #104 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_7  #104 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, (TableName, TableArrayName)):  #104 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_temp_6  #104 (line in Coconut source)
                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                        _coconut_match_check_2 = True  #104 (line in Coconut source)
            if _coconut_match_check_2:  #104 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #104 (line in Coconut source)
                item = _coconut_match_set_name_item  #104 (line in Coconut source)
                children = _coconut_match_set_name_children  #104 (line in Coconut source)
                if _array_above(item.key.unKey, toml):  #104 (line in Coconut source)

                    return _coconut_tail_call_of(_added_below)(toml, item, children)  #105 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut_match_check_2 = False  #104 (line in Coconut source)

        if not _coconut_match_check_2:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs):  #106 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #106 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, KeyVal):  #106 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, KeyVal, 'KeyVal', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_9[0]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_2 = True  #106 (line in Coconut source)
            if _coconut_match_check_2:  #106 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #106 (line in Coconut source)
                k = _coconut_match_set_name_k  #106 (line in Coconut source)
                if k in toml.tomlPairs:  #106 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(DuplicateKey(k))  #106 (line in Coconut source)
                else:  #106 (line in Coconut source)
                    _coconut_match_check_2 = False  #106 (line in Coconut source)

        if not _coconut_match_check_2:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs):  #107 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #107 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, KeyVal):  #107 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, KeyVal, 'KeyVal', 2)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #107 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_11[0]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_2 = True  #107 (line in Coconut source)
            if _coconut_match_check_2:  #107 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #107 (line in Coconut source)
                k = _coconut_match_set_name_k  #107 (line in Coconut source)
                if _is_table(k, toml):  #107 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(SameNameKeyTable(k))  #107 (line in Coconut source)
                else:  #107 (line in Coconut source)
                    _coconut_match_check_2 = False  #107 (line in Coconut source)

        if not _coconut_match_check_2:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs):  #108 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #108 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, KeyVal):  #108 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, KeyVal, 'KeyVal', 2)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_13[0]  #108 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_13[1]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_2 = True  #108 (line in Coconut source)
            if _coconut_match_check_2:  #108 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #108 (line in Coconut source)
                k = _coconut_match_set_name_k  #108 (line in Coconut source)
                v = _coconut_match_set_name_v  #108 (line in Coconut source)

                return _coconut_tail_call_of(Right)(insertKeyVal(k, v, toml))  #108 (line in Coconut source)

        if not _coconut_match_check_2:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs) and ("item" not in _coconut_match_kwargs):  #109 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #109 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (InlineTableArray, TableArrayName)):  #109 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_args[1]  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_2 = True  #109 (line in Coconut source)
            if _coconut_match_check_2:  #109 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #109 (line in Coconut source)
                item = _coconut_match_set_name_item  #109 (line in Coconut source)
                if _is_table(item.key, toml):  #109 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(SameNameTableArray(item.key))  #110 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut_match_check_2 = False  #109 (line in Coconut source)

        if not _coconut_match_check_2:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs) and ("item" not in _coconut_match_kwargs):  #111 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_args[1]  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_2 = True  #111 (line in Coconut source)
            if _coconut_match_check_2:  #111 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #111 (line in Coconut source)
                item = _coconut_match_set_name_item  #111 (line in Coconut source)
                if item.key in toml.tomlPairs:  #111 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(SameNameKeyTable(item.key))  #111 (line in Coconut source)
                else:  #111 (line in Coconut source)
                    _coconut_match_check_2 = False  #111 (line in Coconut source)

        if not _coconut_match_check_2:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs):  #112 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, InlineTableArray):  #112 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, InlineTableArray, 'InlineTableArray', 2)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_15[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_2 = True  #112 (line in Coconut source)
            if _coconut_match_check_2:  #112 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #112 (line in Coconut source)
                k = _coconut_match_set_name_k  #112 (line in Coconut source)
                if k in toml.tomlTableArrays:  #112 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(DuplicateTable(k))  #112 (line in Coconut source)
                else:  #112 (line in Coconut source)
                    _coconut_match_check_2 = False  #112 (line in Coconut source)

        if not _coconut_match_check_2:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #113 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, InlineTableArray):  #113 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, InlineTableArray, 'InlineTableArray', 2)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_17[0]  #113 (line in Coconut source)
                        _coconut_match_set_name_tables = _coconut_match_temp_17[1]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_2 = True  #113 (line in Coconut source)
            if _coconut_match_check_2:  #113 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #113 (line in Coconut source)
                k = _coconut_match_set_name_k  #113 (line in Coconut source)
                tables = _coconut_match_set_name_tables  #113 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_complex_partial(insertTableArrays, {0: k, 2: toml}, 3, ()), asTypeOf(traverse(_inline, tables), Right([])))  #114 (line in Coconut source)

        if not _coconut_match_check_2:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("toml" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("children" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #115 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("children")  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, TableArrayName):  #115 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, TableArrayName, 'TableArrayName', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    _coconut_match_set_name_children = _coconut_match_temp_19  #115 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_20[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_2 = True  #115 (line in Coconut source)
            if _coconut_match_check_2:  #115 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #115 (line in Coconut source)
                k = _coconut_match_set_name_k  #115 (line in Coconut source)
                children = _coconut_match_set_name_children  #115 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #116 (line in Coconut source)
                    lambda table: insertTableArrays(k, (*toml.tomlTableArrays.get(k, ()), table), toml),  #117 (line in Coconut source)
                    validateItemForest(children))  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs) and ("item" not in _coconut_match_kwargs):  #119 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #119 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_args[1]  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_2 = True  #119 (line in Coconut source)
            if _coconut_match_check_2:  #119 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #119 (line in Coconut source)
                item = _coconut_match_set_name_item  #119 (line in Coconut source)
                if item.key in toml.tomlTableArrays:  #119 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(SameNameTableArray(item.key))  #119 (line in Coconut source)
                else:  #119 (line in Coconut source)
                    _coconut_match_check_2 = False  #119 (line in Coconut source)

        if not _coconut_match_check_2:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs) and ("item" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_args[1]  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_2 = True  #120 (line in Coconut source)
            if _coconut_match_check_2:  #120 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #120 (line in Coconut source)
                item = _coconut_match_set_name_item  #120 (line in Coconut source)
                if _is_table(item.key, toml):  #120 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(DuplicateTable(item.key))  #120 (line in Coconut source)
                else:  #120 (line in Coconut source)
                    _coconut_match_check_2 = False  #120 (line in Coconut source)

        if not _coconut_match_check_2:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs):  #121 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, InlineTable):  #121 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, InlineTable, 'InlineTable', 2)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_22[0]  #121 (line in Coconut source)
                        _coconut_match_set_name_table = _coconut_match_temp_22[1]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_2 = True  #121 (line in Coconut source)
            if _coconut_match_check_2:  #121 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #121 (line in Coconut source)
                k = _coconut_match_set_name_k  #121 (line in Coconut source)
                table = _coconut_match_set_name_table  #121 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_complex_partial(insertTable, {0: k, 2: toml}, 3, ()), _inline(table))  #121 (line in Coconut source)

        if not _coconut_match_check_2:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("toml" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("children" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #122 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #122 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("children")  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, TableName):  #122 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, TableName, 'TableName', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    _coconut_match_set_name_children = _coconut_match_temp_24  #122 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_25[0]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_2 = True  #122 (line in Coconut source)
            if _coconut_match_check_2:  #122 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #122 (line in Coconut source)
                k = _coconut_match_set_name_k  #122 (line in Coconut source)
                children = _coconut_match_set_name_children  #122 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_complex_partial(insertTable, {0: k, 2: toml}, 3, ()), validateItemForest(children))  #122 (line in Coconut source)



        if _coconut_match_check_2 is False:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _added:', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)




def _array_above(pieces: T.Tuple[str, ...], toml: TOML) -> bool:  #125 (line in Coconut source)
    """Whether something with this name goes into the last table of an array."""  #126 (line in Coconut source)
    return any(  #127 (line in Coconut source)
        (Key(outer) in toml.tomlTableArrays or maybe(False, _coconut_partial(_array_above, rest), lookup(Key(outer), toml.tomlTables))  #128 (line in Coconut source)
        for outer, rest in _splits(pieces)))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_array_above)  #125 (line in Coconut source)


def _splits(pieces: T.Tuple[str, ...]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Tuple[str, ...], T.Tuple[str, ...]])]:  #133 (line in Coconut source)
    return ((pieces[:i], pieces[i:]) for i in range(1, len(pieces)))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_splits)  #133 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def _added_below(toml: TOML, item: TomlItem, children: T.List[Tree[TomlItem]]) -> Either[ValidationError, TOML]:  #137 (line in Coconut source)
    outer, rest = next(  #138 (line in Coconut source)
        ((Key(outer), rest) for outer, rest in _splits(item.key.unKey)  #139 (line in Coconut source)
        if Key(outer) in toml.tomlTableArrays or _array_above(rest, _table_at(Key(outer), toml))))  #140 (line in Coconut source)
    inner = setTableName(Key(rest), item)  #142 (line in Coconut source)
    if outer in toml.tomlTableArrays:  #143 (line in Coconut source)
        *before, table = toml.tomlTableArrays[outer]  #144 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda new: insertTableArrays(outer, (*before, new), toml), _added(table, inner, children))  #145 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(insertTable, {0: outer, 2: toml}, 3, ()), _added(_table_at(outer, toml), inner, children))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_added_below)  #137 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _table_at(k: Key, toml: TOML) -> TOML:  #149 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(TOML(), ident, lookup(k, toml.tomlTables))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_at)  #149 (line in Coconut source)


def _is_table(k: Key, toml: TOML) -> bool:  #152 (line in Coconut source)
    return (isinstance)(lookup(k, toml.tomlTables), Just)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_table)  #152 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def _inline(table: Table) -> Either[ValidationError, TOML]:  #155 (line in Coconut source)
    return _coconut_tail_call_of(validateItemForest)((Tree(item, []) for item in table.unTable))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inline)  #155 (line in Coconut source)


def _conflicts(prefix: T.Tuple[str, ...], ps: _coconut.typing.Iterable[Part]) -> _coconut.typing.Iterable[ValidationError]:  #159 (line in Coconut source)
    """Names with two things at them that are written differently, as in a.b = 1 and [a.b]."""  #160 (line in Coconut source)
    return flatten((_name_conflicts((*prefix, piece), xs) for piece, xs in byFirstPiece(ps).items()))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conflicts)  #159 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def _name_conflicts(name: T.Tuple[str, ...], ps: T.List[Part]) -> _coconut.typing.Iterable[ValidationError]:  #164 (line in Coconut source)
    here = [x for pieces, x in ps if not pieces]  #165 (line in Coconut source)
    if all(((isinstance)(x, TOML) for x in here)):  #166 (line in Coconut source)
# a table can't also be written as a.b = 1 in the one that it's in
        dotted = here and any(((isinstance)(x, Value) for pieces, x in ps if pieces))  #168 (line in Coconut source)
        if dotted:  #169 (line in Coconut source)
            return [DuplicateTable(Key(name)),]  #169 (line in Coconut source)
        return _coconut_tail_call_of(_conflicts)(name, ps)  #169 (line in Coconut source)
    elif len(ps) > 1:  #170 (line in Coconut source)
        return [(SameNameKeyTable if any(((isinstance)(x, Value) for x in here)) else SameNameTableArray)(Key(name)),]  #171 (line in Coconut source)
    return [] if (isinstance)(here[0], Value) else flatten((_conflicts(name, parts(table)) for table in here[0]))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_conflicts)  #164 (line in Coconut source)


__all__ = [  #175 (line in Coconut source)
    "ValidationError",  #176 (line in Coconut source)
    "validateItems",  #177 (line in Coconut source)
    "groupItems",  #178 (line in Coconut source)
    "groupWithParent",  #179 (line in Coconut source)
    "validateItemForest",  #180 (line in Coconut source)
    "DuplicateKey",  #181 (line in Coconut source)
    "DuplicateTable",  #182 (line in Coconut source)
    "SameNameKeyTable",  #183 (line in Coconut source)
    "SameNameTableArray"]  #184 (line in Coconut source)
