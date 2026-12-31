#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf6f951c0

# Compiled with Coconut version 3.4.0-post_dev117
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
    _coconut_header_info = ('3.4.0-post_dev117', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from prelude.Toml.Type.Key import FstIsPref  #22 (line in Coconut source)
from prelude.Toml.Type.Key import Key  #22 (line in Coconut source)
from prelude.Toml.Type.Key import keysDiff  #22 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import lookup  #23 (line in Coconut source)
from prelude.Toml.Type.TOML import TOML  #24 (line in Coconut source)
from prelude.Toml.Type.TOML import Part  #24 (line in Coconut source)
from prelude.Toml.Type.TOML import byFirstPiece  #24 (line in Coconut source)
from prelude.Toml.Type.TOML import insertKeyVal  #24 (line in Coconut source)
from prelude.Toml.Type.TOML import insertTable  #24 (line in Coconut source)
from prelude.Toml.Type.TOML import insertTableArrays  #24 (line in Coconut source)
from prelude.Toml.Type.TOML import parts  #24 (line in Coconut source)
from prelude.Toml.Type.Value import Value  #33 (line in Coconut source)


class _coconut_union_ValidationError(_coconut.union_base):  #36 (line in Coconut source)
    """
    data ValidationError = DuplicateKey Key | DuplicateTable Key | SameNameKeyTable Key | SameNameTableArray Key
    """  #39 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DuplicateKey], _coconut.typing.Type[DuplicateTable], _coconut.typing.Type[SameNameKeyTable], _coconut.typing.Type[SameNameTableArray]], ...]]'  #36 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ValidationError]]'  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        _coconut_union_variants = ('DuplicateKey', 'DuplicateTable', 'SameNameKeyTable', 'SameNameTableArray')  #36 (line in Coconut source)

    def __str__(self: ValidationError) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)
        return f'{type(self).__name__} {".".join(self.key.unKey)}'  #46 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #36 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ValidationError = _coconut.class_named(_coconut_py_str('ValidationError'))(_coconut_union_ValidationError)  #36 (line in Coconut source)
class DuplicateKey(_coconut_union_ValidationError, _coconut.NamedTuple("DuplicateKey", [("key", 'Key')]), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('key',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        key: Key  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #40 (line in Coconut source)
class DuplicateTable(_coconut_union_ValidationError, _coconut.NamedTuple("DuplicateTable", [("key", 'Key')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('key',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        key: Key  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #41 (line in Coconut source)
class SameNameKeyTable(_coconut_union_ValidationError, _coconut.NamedTuple("SameNameKeyTable", [("key", 'Key')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('key',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        key: Key  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #42 (line in Coconut source)
class SameNameTableArray(_coconut_union_ValidationError, _coconut.NamedTuple("SameNameTableArray", [("key", 'Key')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('key',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        key: Key  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #43 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    ValidationError: _coconut.typing.TypeAlias = DuplicateKey | DuplicateTable | SameNameKeyTable | SameNameTableArray  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_union_ValidationError.__union_variants__ = (DuplicateKey, DuplicateTable, SameNameKeyTable, SameNameTableArray)  #36 (line in Coconut source)
    _coconut_union_ValidationError.__union__ = _coconut_union_ValidationError  #36 (line in Coconut source)
    ValidationError = _coconut_union_ValidationError  #36 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def validateItems(items: _coconut.typing.Iterable[TomlItem]) -> Either[ValidationError, TOML]:  #49 (line in Coconut source)
    """
    validateItems :: [TomlItem] -> Either ValidationError TOML
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of((bind))(validateItemForest(groupItems(items)),  #53 (line in Coconut source)
        (lambda toml: Left(error) if (  #54 (line in Coconut source)
            error := next(iter(_conflicts((), parts(toml))), None)  #55 (line in Coconut source)
        ) is not None else Right(toml)))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateItems)  #49 (line in Coconut source)


def groupItems(items: _coconut.typing.Iterable[TomlItem]) -> T.List[Tree[TomlItem]]:  #60 (line in Coconut source)
    """
    groupItems :: [TomlItem] -> Forest TomlItem
    -- with what's in each table under it
    """  #64 (line in Coconut source)
    return groupWithParent(nothing, items)[0]  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupItems)  #60 (line in Coconut source)


def groupWithParent(  #68 (line in Coconut source)
    parent: Maybe[Key],  #69 (line in Coconut source)
    items: _coconut.typing.Iterable[TomlItem]) -> (  #70 (line in Coconut source)
    _coconut.typing.Tuple[T.List[Tree[TomlItem]], T.List[TomlItem]]):  #71 (line in Coconut source)
    """
    groupWithParent :: Maybe Key -> [TomlItem] -> (Forest TomlItem, [TomlItem])
    -- those in the parent table, and the rest
    """  #75 (line in Coconut source)
    _coconut_where_all_items_0 = list(items)  #77 (line in Coconut source)
    _coconut_where_forest_0, _coconut_where_end_0 = _grouped(parent, _coconut_where_all_items_0, 0)  #78 (line in Coconut source)


    return (_coconut_where_forest_0, _coconut_where_all_items_0[_coconut_where_end_0:])  #76 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupWithParent)  #68 (line in Coconut source)


def _grouped(  #81 (line in Coconut source)
    parent: Maybe[Key],  #82 (line in Coconut source)
    items: T.List[TomlItem],  #83 (line in Coconut source)
    start: int) -> (  #84 (line in Coconut source)
    _coconut.typing.Tuple[T.List[Tree[TomlItem]], int]):  #85 (line in Coconut source)
    _coconut_where_nodes_0 = (list)(unfold(_coconut_partial(_next_node, parent, items), start))  #87 (line in Coconut source)


    return ([node for node, _ in _coconut_where_nodes_0], _coconut_where_nodes_0[-1][1] if _coconut_where_nodes_0 else start)  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grouped)  #81 (line in Coconut source)


def _next_node(  #90 (line in Coconut source)
    parent: Maybe[Key],  #91 (line in Coconut source)
    items: T.List[TomlItem],  #92 (line in Coconut source)
    i: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[Tree[TomlItem], int]), int])]:  #93 (line in Coconut source)
    """The item at i, and the index after everything in it, or None if it isn't in the parent."""  #95 (line in Coconut source)
    if i >= len(items):  #96 (line in Coconut source)
        return None  #97 (line in Coconut source)
    name = _name_in(parent, items[i])  #98 (line in Coconut source)
    if name is None:  #99 (line in Coconut source)
        return None  #100 (line in Coconut source)
    children, end = (  #101 (line in Coconut source)
        _grouped(Just(items[i].key), items, i + 1)  #102 (line in Coconut source)
        if (isinstance)(items[i], (TableName, TableArrayName))  #103 (line in Coconut source)
        else ([], i + 1))  #104 (line in Coconut source)
    return ((Tree(setTableName(name, items[i]), children), end), end)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_node)  #90 (line in Coconut source)


if TYPE_CHECKING:  #109 (line in Coconut source)
    def _name_in(parent: Maybe[Key], item: TomlItem) -> _coconut.typing.Optional[Key]:  #109 (line in Coconut source)
        """An item's name in the parent table, or None if it isn't in it."""  #109 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        if _coconut.isinstance(parent, Just) and _coconut.bool():  #112 (line in Coconut source)
            _coconut_case_item_0 = _coconut_sentinel  #112 (line in Coconut source)
            _coconut_case_parent_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(parent))[0]  #112 (line in Coconut source)
            _coconut_match_to_0 = keysDiff(_coconut_case_parent_0, _coconut_case_item_0.key)  #113 (line in Coconut source)
            _coconut_match_check_0 = False  #113 (line in Coconut source)
            if TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #113 (line in Coconut source)
                rest = _coconut_sentinel  #113 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_to_0, FstIsPref):  #113 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, FstIsPref, 'FstIsPref', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #113 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_0[0]  #113 (line in Coconut source)
                    _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                return rest  #114 (line in Coconut source)
            return None  #115 (line in Coconut source)
        return item.key  #116 (line in Coconut source)


else:  #109 (line in Coconut source)
    @_coconut_match_params('1 parent, item', {"parent": 'Maybe[Key]', "item": 'TomlItem', "return": '_coconut.typing.Optional[Key]'})  #109 (line in Coconut source)
    def _name_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """An item's name in the parent table, or None if it isn't in it."""  #109 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #109 (line in Coconut source)
        if not _coconut_match_check_1:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("item" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("item")  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Just):  #112 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_parent = _coconut_match_temp_3[0]  #112 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_2, (TableName, TableArrayName)):  #112 (line in Coconut source)
                            _coconut_match_set_name_item = _coconut_match_temp_2  #112 (line in Coconut source)
                            if not _coconut_match_kwargs:  #112 (line in Coconut source)
                                _coconut_match_check_1 = True  #112 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #112 (line in Coconut source)
                        _coconut_match_check_1 = None  #112 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Just, 'Just', 1, ())  #112 (line in Coconut source)
            if _coconut_match_check_1:  #112 (line in Coconut source)
                parent = _coconut_match_set_name_parent  #112 (line in Coconut source)
                item = _coconut_match_set_name_item  #112 (line in Coconut source)

                _coconut_match_to_0 = keysDiff(parent, item.key)  #113 (line in Coconut source)
                _coconut_match_check_0 = False  #113 (line in Coconut source)
                if TYPE_CHECKING:  #113 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #113 (line in Coconut source)
                    rest = _coconut_sentinel  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_to_0, FstIsPref):  #113 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, FstIsPref, 'FstIsPref', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    if _coconut_match_temp_0 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_0[0]  #113 (line in Coconut source)
                        _coconut_match_check_0 = True  #113 (line in Coconut source)
                if _coconut_match_check_0:  #113 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #113 (line in Coconut source)
                if _coconut_match_check_0:  #113 (line in Coconut source)
                    return rest  #114 (line in Coconut source)
                return None  #115 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("item" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("item")  #116 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_temp_4  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_1 = True  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                item = _coconut_match_set_name_item  #116 (line in Coconut source)

                return item.key  #116 (line in Coconut source)



        if not _coconut_match_check_1:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _name_in', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #109 (line in Coconut source)




def validateItemForest(forest: _coconut.typing.Iterable[Tree[TomlItem]]) -> Either[ValidationError, TOML]:  #119 (line in Coconut source)
    """
    validateItemForest :: Forest TomlItem -> Either ValidationError TOML
    """  #122 (line in Coconut source)
    return reduce(  #123 (line in Coconut source)
        lambda done, node: (bind)(done, (_coconut_complex_partial(_added, {1: node.rootLabel, 2: node.subForest}, 3, ()))),  #124 (line in Coconut source)
        forest,  #125 (line in Coconut source)
        T.cast(Either[ValidationError, TOML], Right(TOML())))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateItemForest)  #119 (line in Coconut source)


if TYPE_CHECKING:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def _added(toml: TOML, item: TomlItem, children: T.List[Tree[TomlItem]]) -> Either[ValidationError, TOML]:  #130 (line in Coconut source)
        """toml with an item in it, and what's in that."""  #130 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #130 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(KeyVal, 2)[0] or KeyVal) or _coconut.isinstance(item, _coconut.unhandled_data_type(InlineTableArray, 2)[0] or InlineTableArray) or _coconut.isinstance(item, _coconut.unhandled_data_type(TableArrayName, 1)[0] or TableArrayName) or _coconut.isinstance(item, _coconut.unhandled_data_type(InlineTable, 2)[0] or InlineTable) or _coconut.isinstance(item, _coconut.unhandled_data_type(TableName, 1)[0] or TableName):  #130 (line in Coconut source)
                pass  #130 (line in Coconut source)
            else:  #130 (line in Coconut source)
                _coconut.match_must_be_total(item)  #130 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, KeyVal, 'KeyVal', 2)  # type: _coconut_matched_fields  #143 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, KeyVal, 'KeyVal', 2)  # type: _coconut_matched_fields  #144 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, KeyVal, 'KeyVal', 2)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, InlineTableArray, 'InlineTableArray', 2)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, InlineTableArray, 'InlineTableArray', 2)  # type: _coconut_matched_fields  #158 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, TableArrayName, 'TableArrayName', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, InlineTable, 'InlineTable', 2)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, TableName, 'TableName', 1)  # type: _coconut_matched_fields  #177 (line in Coconut source)
        if _coconut.bool():  #140 (line in Coconut source)
            _coconut_case_item_1 = _coconut_sentinel  #137 (line in Coconut source)
            if _array_above(_coconut_case_item_1.key.unKey, toml):  #140 (line in Coconut source)
                return _added_below(toml, _coconut_case_item_1, children)  #142 (line in Coconut source)
        if _coconut.isinstance(item, KeyVal):  #143 (line in Coconut source)
            _coconut_case_toml_0 = _coconut_sentinel  #143 (line in Coconut source)
            _coconut_case_k_0 = _coconut.data_fields_tuple(_coconut.fields_of(KeyVal)(item))[0]  #143 (line in Coconut source)
            if _coconut_case_k_0 in _coconut_case_toml_0.tomlPairs:  #143 (line in Coconut source)
                return Left(DuplicateKey(_coconut_case_k_0))  #143 (line in Coconut source)
        if _coconut.isinstance(item, KeyVal):  #144 (line in Coconut source)
            _coconut_case_toml_1 = _coconut_sentinel  #144 (line in Coconut source)
            _coconut_case_k_1 = _coconut.data_fields_tuple(_coconut.fields_of(KeyVal)(item))[0]  #144 (line in Coconut source)
            if _is_table(_coconut_case_k_1, _coconut_case_toml_1):  #144 (line in Coconut source)
                return Left(SameNameKeyTable(_coconut_case_k_1))  #144 (line in Coconut source)
        if _coconut.isinstance(item, KeyVal):  #145 (line in Coconut source)
            _coconut_case_toml_2 = _coconut_case_k_2 = _coconut_sentinel  #145 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(KeyVal)(item))[1]  #145 (line in Coconut source)
            return Right(insertKeyVal(_coconut_case_k_2, v, _coconut_case_toml_2))  #145 (line in Coconut source)
        if _coconut.bool():  #149 (line in Coconut source)
            _coconut_case_toml_3 = _coconut_case_item_2 = _coconut_sentinel  #146 (line in Coconut source)
            if _is_table(_coconut_case_item_2.key, _coconut_case_toml_3):  #149 (line in Coconut source)
                return Left(SameNameTableArray(_coconut_case_item_2.key))  #151 (line in Coconut source)
        _coconut_case_toml_4 = _coconut_case_item_3 = _coconut_sentinel  #152 (line in Coconut source)
        if _coconut_case_item_3.key in _coconut_case_toml_4.tomlPairs:  #152 (line in Coconut source)
            return Left(SameNameKeyTable(_coconut_case_item_3.key))  #152 (line in Coconut source)
        if _coconut.isinstance(item, InlineTableArray):  #155 (line in Coconut source)
            _coconut_case_toml_5 = _coconut_case_k_3 = _coconut_sentinel  #153 (line in Coconut source)
            if _coconut_case_k_3 in _coconut_case_toml_5.tomlTableArrays:  #156 (line in Coconut source)
                return Left(DuplicateTable(_coconut_case_k_3))  #157 (line in Coconut source)
        if _coconut.isinstance(item, InlineTableArray):  #158 (line in Coconut source)
            _coconut_case_toml_6 = _coconut_case_k_4 = _coconut_sentinel  #158 (line in Coconut source)
            tables = _coconut.data_fields_tuple(_coconut.fields_of(InlineTableArray)(item))[1]  #158 (line in Coconut source)
            return (fmap)(  #159 (line in Coconut source)
                _coconut_complex_partial(insertTableArrays, {0: _coconut_case_k_4, 2: _coconut_case_toml_6}, 3, ()),  #160 (line in Coconut source)
                asTypeOf(traverse(_inline, tables), Right([])))  #159 (line in Coconut source)
        if _coconut.isinstance(item, TableArrayName):  #162 (line in Coconut source)
            _coconut_case_toml_7 = _coconut_case_k_5 = _coconut_sentinel  #162 (line in Coconut source)
            return (fmap)(  #163 (line in Coconut source)
                lambda table: insertTableArrays(  #164 (line in Coconut source)
                    _coconut_case_k_5, (*_coconut_case_toml_7.tomlTableArrays.get(_coconut_case_k_5, ()), table), _coconut_case_toml_7),  #165 (line in Coconut source)
                validateItemForest(children))  #163 (line in Coconut source)
        _coconut_case_toml_8 = _coconut_case_item_4 = _coconut_sentinel  #168 (line in Coconut source)
        if _coconut_case_item_4.key in _coconut_case_toml_8.tomlTableArrays:  #171 (line in Coconut source)
            return Left(SameNameTableArray(_coconut_case_item_4.key))  #172 (line in Coconut source)
        _coconut_case_toml_9 = _coconut_case_item_5 = _coconut_sentinel  #173 (line in Coconut source)
        if _is_table(_coconut_case_item_5.key, _coconut_case_toml_9):  #173 (line in Coconut source)
            return Left(DuplicateTable(_coconut_case_item_5.key))  #173 (line in Coconut source)
        if _coconut.isinstance(item, InlineTable):  #174 (line in Coconut source)
            _coconut_case_toml_10 = _coconut_case_k_6 = _coconut_sentinel  #174 (line in Coconut source)
            _coconut_case_table_0 = _coconut.data_fields_tuple(_coconut.fields_of(InlineTable)(item))[1]  #174 (line in Coconut source)
            return (fmap)(  #174 (line in Coconut source)
                _coconut_complex_partial(insertTable, {0: _coconut_case_k_6, 2: _coconut_case_toml_10}, 3, ()),  #175 (line in Coconut source)
                _inline(_coconut_case_table_0))  #174 (line in Coconut source)
        if _coconut.isinstance(item, TableName):  #177 (line in Coconut source)
            _coconut_case_toml_11 = _coconut_case_k_7 = _coconut_sentinel  #177 (line in Coconut source)
            return (fmap)(  #177 (line in Coconut source)
                _coconut_complex_partial(insertTable, {0: _coconut_case_k_7, 2: _coconut_case_toml_11}, 3, ()),  #178 (line in Coconut source)
                validateItemForest(children))  #177 (line in Coconut source)


        raise _coconut.NotImplementedError  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    @_coconut_match_params('0 toml, item, children', {"toml": 'TOML', "item": 'TomlItem', "children": 'T.List[Tree[TomlItem]]', "return": 'Either[ValidationError, TOML]'})  #130 (line in Coconut source)
    def _added(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)
        """toml with an item in it, and what's in that."""  #130 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #130 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #130 (line in Coconut source)
        if not _coconut_match_check_2:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("toml" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("item" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("children" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("toml")  #137 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("item")  #137 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("children")  #137 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_temp_5  #137 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_7  #137 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, (TableName, TableArrayName)):  #137 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_temp_6  #137 (line in Coconut source)
                    if not _coconut_match_kwargs:  #137 (line in Coconut source)
                        _coconut_match_check_2 = True  #137 (line in Coconut source)
            if _coconut_match_check_2:  #137 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #137 (line in Coconut source)
                item = _coconut_match_set_name_item  #137 (line in Coconut source)
                children = _coconut_match_set_name_children  #137 (line in Coconut source)
                if _array_above(item.key.unKey, toml):  #140 (line in Coconut source)

                    return _coconut_tail_call_of(_added_below)(toml, item, children)  #142 (line in Coconut source)
                else:  #140 (line in Coconut source)
                    _coconut_match_check_2 = False  #137 (line in Coconut source)

        if not _coconut_match_check_2:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs):  #143 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #143 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #143 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, KeyVal):  #143 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, KeyVal, 'KeyVal', 2)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #143 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_9[0]  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_2 = True  #143 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #143 (line in Coconut source)
                        _coconut_match_check_2 = None  #143 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, KeyVal, 'KeyVal', 2, ())  #143 (line in Coconut source)
            if _coconut_match_check_2:  #143 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #143 (line in Coconut source)
                k = _coconut_match_set_name_k  #143 (line in Coconut source)
                if k in toml.tomlPairs:  #143 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(DuplicateKey(k))  #143 (line in Coconut source)
                else:  #143 (line in Coconut source)
                    _coconut_match_check_2 = False  #143 (line in Coconut source)

        if not _coconut_match_check_2:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs):  #144 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #144 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, KeyVal):  #144 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, KeyVal, 'KeyVal', 2)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #144 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_11[0]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_2 = True  #144 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #144 (line in Coconut source)
                        _coconut_match_check_2 = None  #144 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, KeyVal, 'KeyVal', 2, ())  #144 (line in Coconut source)
            if _coconut_match_check_2:  #144 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #144 (line in Coconut source)
                k = _coconut_match_set_name_k  #144 (line in Coconut source)
                if _is_table(k, toml):  #144 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(SameNameKeyTable(k))  #144 (line in Coconut source)
                else:  #144 (line in Coconut source)
                    _coconut_match_check_2 = False  #144 (line in Coconut source)

        if not _coconut_match_check_2:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs):  #145 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #145 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, KeyVal):  #145 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, KeyVal, 'KeyVal', 2)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #145 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_13[0]  #145 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_13[1]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_2 = True  #145 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #145 (line in Coconut source)
                        _coconut_match_check_2 = None  #145 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, KeyVal, 'KeyVal', 2, ())  #145 (line in Coconut source)
            if _coconut_match_check_2:  #145 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #145 (line in Coconut source)
                k = _coconut_match_set_name_k  #145 (line in Coconut source)
                v = _coconut_match_set_name_v  #145 (line in Coconut source)

                return _coconut_tail_call_of(Right)(insertKeyVal(k, v, toml))  #145 (line in Coconut source)

        if not _coconut_match_check_2:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs) and ("item" not in _coconut_match_kwargs):  #146 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #146 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (InlineTableArray, TableArrayName)):  #146 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_args[1]  #146 (line in Coconut source)
                    if not _coconut_match_kwargs:  #146 (line in Coconut source)
                        _coconut_match_check_2 = True  #146 (line in Coconut source)
            if _coconut_match_check_2:  #146 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #146 (line in Coconut source)
                item = _coconut_match_set_name_item  #146 (line in Coconut source)
                if _is_table(item.key, toml):  #149 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(SameNameTableArray(item.key))  #151 (line in Coconut source)
                else:  #149 (line in Coconut source)
                    _coconut_match_check_2 = False  #146 (line in Coconut source)

        if not _coconut_match_check_2:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs) and ("item" not in _coconut_match_kwargs):  #152 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #152 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_args[1]  #152 (line in Coconut source)
                if not _coconut_match_kwargs:  #152 (line in Coconut source)
                    _coconut_match_check_2 = True  #152 (line in Coconut source)
            if _coconut_match_check_2:  #152 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #152 (line in Coconut source)
                item = _coconut_match_set_name_item  #152 (line in Coconut source)
                if item.key in toml.tomlPairs:  #152 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(SameNameKeyTable(item.key))  #152 (line in Coconut source)
                else:  #152 (line in Coconut source)
                    _coconut_match_check_2 = False  #152 (line in Coconut source)

        if not _coconut_match_check_2:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs):  #153 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #153 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, InlineTableArray):  #153 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, InlineTableArray, 'InlineTableArray', 2)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #153 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_15[0]  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_2 = True  #153 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #153 (line in Coconut source)
                        _coconut_match_check_2 = None  #153 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, InlineTableArray, 'InlineTableArray', 2, ())  #153 (line in Coconut source)
            if _coconut_match_check_2:  #153 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #153 (line in Coconut source)
                k = _coconut_match_set_name_k  #153 (line in Coconut source)
                if k in toml.tomlTableArrays:  #156 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(DuplicateTable(k))  #157 (line in Coconut source)
                else:  #156 (line in Coconut source)
                    _coconut_match_check_2 = False  #153 (line in Coconut source)

        if not _coconut_match_check_2:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs):  #158 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #158 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, InlineTableArray):  #158 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, InlineTableArray, 'InlineTableArray', 2)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #158 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_17[0]  #158 (line in Coconut source)
                        _coconut_match_set_name_tables = _coconut_match_temp_17[1]  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_2 = True  #158 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #158 (line in Coconut source)
                        _coconut_match_check_2 = None  #158 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_16, InlineTableArray, 'InlineTableArray', 2, ())  #158 (line in Coconut source)
            if _coconut_match_check_2:  #158 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #158 (line in Coconut source)
                k = _coconut_match_set_name_k  #158 (line in Coconut source)
                tables = _coconut_match_set_name_tables  #158 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #159 (line in Coconut source)
                    _coconut_complex_partial(insertTableArrays, {0: k, 2: toml}, 3, ()),  #160 (line in Coconut source)
                    asTypeOf(traverse(_inline, tables), Right([])))  #159 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("toml" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("children" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #162 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #162 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("children")  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, TableArrayName):  #162 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, TableArrayName, 'TableArrayName', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    _coconut_match_set_name_children = _coconut_match_temp_19  #162 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_20[0]  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_2 = True  #162 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #162 (line in Coconut source)
                        _coconut_match_check_2 = None  #162 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_18, TableArrayName, 'TableArrayName', 1, ())  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #162 (line in Coconut source)
                k = _coconut_match_set_name_k  #162 (line in Coconut source)
                children = _coconut_match_set_name_children  #162 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #163 (line in Coconut source)
                    lambda table: insertTableArrays(  #164 (line in Coconut source)
                        k, (*toml.tomlTableArrays.get(k, ()), table), toml),  #165 (line in Coconut source)
                    validateItemForest(children))  #163 (line in Coconut source)

        if not _coconut_match_check_2:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #168 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs) and ("item" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #168 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_args[1]  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_2 = True  #168 (line in Coconut source)
            if _coconut_match_check_2:  #168 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #168 (line in Coconut source)
                item = _coconut_match_set_name_item  #168 (line in Coconut source)
                if item.key in toml.tomlTableArrays:  #171 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(SameNameTableArray(item.key))  #172 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    _coconut_match_check_2 = False  #168 (line in Coconut source)

        if not _coconut_match_check_2:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs) and ("item" not in _coconut_match_kwargs):  #173 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #173 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_args[1]  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_2 = True  #173 (line in Coconut source)
            if _coconut_match_check_2:  #173 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #173 (line in Coconut source)
                item = _coconut_match_set_name_item  #173 (line in Coconut source)
                if _is_table(item.key, toml):  #173 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(DuplicateTable(item.key))  #173 (line in Coconut source)
                else:  #173 (line in Coconut source)
                    _coconut_match_check_2 = False  #173 (line in Coconut source)

        if not _coconut_match_check_2:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("toml" not in _coconut_match_kwargs):  #174 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, InlineTable):  #174 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, InlineTable, 'InlineTable', 2)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #174 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_22[0]  #174 (line in Coconut source)
                        _coconut_match_set_name_table = _coconut_match_temp_22[1]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_2 = True  #174 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #174 (line in Coconut source)
                        _coconut_match_check_2 = None  #174 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, InlineTable, 'InlineTable', 2, ())  #174 (line in Coconut source)
            if _coconut_match_check_2:  #174 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #174 (line in Coconut source)
                k = _coconut_match_set_name_k  #174 (line in Coconut source)
                table = _coconut_match_set_name_table  #174 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #174 (line in Coconut source)
                    _coconut_complex_partial(insertTable, {0: k, 2: toml}, 3, ()),  #175 (line in Coconut source)
                    _inline(table))  #174 (line in Coconut source)

        if not _coconut_match_check_2:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("toml" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("children" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_match_args[0]  #177 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #177 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("children")  #177 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, TableName):  #177 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, TableName, 'TableName', 1)  # type: _coconut_matched_fields  #177 (line in Coconut source)
                    _coconut_match_set_name_children = _coconut_match_temp_24  #177 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #177 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_25[0]  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_2 = True  #177 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #177 (line in Coconut source)
                        _coconut_match_check_2 = None  #177 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_23, TableName, 'TableName', 1, ())  #177 (line in Coconut source)
            if _coconut_match_check_2:  #177 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #177 (line in Coconut source)
                k = _coconut_match_set_name_k  #177 (line in Coconut source)
                children = _coconut_match_set_name_children  #177 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #177 (line in Coconut source)
                    _coconut_complex_partial(insertTable, {0: k, 2: toml}, 3, ()),  #178 (line in Coconut source)
                    validateItemForest(children))  #177 (line in Coconut source)



        if not _coconut_match_check_2:  #130 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _added', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #130 (line in Coconut source)




def _array_above(pieces: T.Tuple[str, ...], toml: TOML) -> bool:  #182 (line in Coconut source)
    """Whether something with this name goes into the last table of an array."""  #183 (line in Coconut source)
    return any(  #184 (line in Coconut source)
        (Key(outer) in toml.tomlTableArrays or maybe(  #185 (line in Coconut source)
            False, _coconut_partial(_array_above, rest), lookup(Key(outer), toml.tomlTables))  #186 (line in Coconut source)
        for outer, rest in _splits(pieces)))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_array_above)  #182 (line in Coconut source)


def _splits(pieces: T.Tuple[str, ...]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Tuple[str, ...], T.Tuple[str, ...]])]:  #192 (line in Coconut source)
    return ((pieces[:i], pieces[i:]) for i in range(1, len(pieces)))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_splits)  #192 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def _added_below(  #196 (line in Coconut source)
    toml: TOML,  #197 (line in Coconut source)
    item: TomlItem,  #198 (line in Coconut source)
    children: T.List[Tree[TomlItem]]  #199 (line in Coconut source)
    ) -> Either[ValidationError, TOML]:  #200 (line in Coconut source)
    outer, rest = next(  #201 (line in Coconut source)
        ((Key(outer), rest) for outer, rest in _splits(item.key.unKey)  #202 (line in Coconut source)
        if Key(outer) in toml.tomlTableArrays or _array_above(  #203 (line in Coconut source)
            rest, _table_at(Key(outer), toml))))  #204 (line in Coconut source)
    inner = setTableName(Key(rest), item)  #207 (line in Coconut source)
    if outer in toml.tomlTableArrays:  #208 (line in Coconut source)
        *before, table = toml.tomlTableArrays[outer]  #209 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #210 (line in Coconut source)
            lambda new: insertTableArrays(outer, (*before, new), toml),  #211 (line in Coconut source)
            _added(table, inner, children))  #210 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #213 (line in Coconut source)
        _coconut_complex_partial(insertTable, {0: outer, 2: toml}, 3, ()),  #214 (line in Coconut source)
        _added(_table_at(outer, toml), inner, children))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_added_below)  #196 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _table_at(k: Key, toml: TOML) -> TOML:  #218 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #218 (line in Coconut source)
        TOML(), ident, lookup(k, toml.tomlTables))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_at)  #218 (line in Coconut source)


def _is_table(k: Key, toml: TOML) -> bool:  #223 (line in Coconut source)
    return (isinstance)(lookup(k, toml.tomlTables), Just)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_table)  #223 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def _inline(table: Table) -> Either[ValidationError, TOML]:  #226 (line in Coconut source)
    return _coconut_tail_call_of(validateItemForest)((Tree(item, []) for item in table.unTable))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inline)  #226 (line in Coconut source)


def _conflicts(prefix: T.Tuple[str, ...], ps: _coconut.typing.Iterable[Part]) -> _coconut.typing.Iterable[ValidationError]:  #230 (line in Coconut source)
    """Names with two things at them that are written differently, as in a.b = 1 and [a.b]."""  #231 (line in Coconut source)
    return flatten(  #232 (line in Coconut source)
        (_name_conflicts((*prefix, piece), xs) for piece, xs in byFirstPiece(ps).items()))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conflicts)  #230 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def _name_conflicts(name: T.Tuple[str, ...], ps: T.List[Part]) -> _coconut.typing.Iterable[ValidationError]:  #237 (line in Coconut source)
    here = [x for pieces, x in ps if not pieces]  #238 (line in Coconut source)
    if all(((isinstance)(x, TOML) for x in here)):  #239 (line in Coconut source)
        # a table can't also be written as a.b = 1 in the one that it's in
        dotted = here and any(((isinstance)(x, Value) for pieces, x in ps if pieces))  #241 (line in Coconut source)
        if dotted:  #242 (line in Coconut source)
            return [DuplicateTable(Key(name)),]  #242 (line in Coconut source)
        return _coconut_tail_call_of(_conflicts)(name, ps)  #242 (line in Coconut source)
    elif len(ps) > 1:  #243 (line in Coconut source)
        return [(  #244 (line in Coconut source)
                SameNameKeyTable  #246 (line in Coconut source)
                if any(((isinstance)(x, Value) for x in here))  #247 (line in Coconut source)
                else SameNameTableArray  #248 (line in Coconut source)
            )(Key(name)),]  #249 (line in Coconut source)
    return ([]  #251 (line in Coconut source)
        if (isinstance)(here[0], Value)  #253 (line in Coconut source)
        else flatten((_conflicts(name, parts(table)) for table in here[0])))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_conflicts)  #237 (line in Coconut source)


__all__ = [  #258 (line in Coconut source)
    "ValidationError",  #259 (line in Coconut source)
    "validateItems",  #260 (line in Coconut source)
    "groupItems",  #261 (line in Coconut source)
    "groupWithParent",  #262 (line in Coconut source)
    "validateItemForest",  #263 (line in Coconut source)
    "DuplicateKey",  #264 (line in Coconut source)
    "DuplicateTable",  #265 (line in Coconut source)
    "SameNameKeyTable",  #266 (line in Coconut source)
    "SameNameTableArray"]  #267 (line in Coconut source)
