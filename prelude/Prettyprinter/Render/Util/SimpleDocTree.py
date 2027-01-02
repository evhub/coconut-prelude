#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7dbd231a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Prettyprinter/Render/Util/SimpleDocTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Prettyprinter.Render.Util.SimpleDocTree (the prettyprinter package):
renderers that work on a tree, for formats where what's annotated goes
inside of something, like HTML.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import mconcat  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.foldable import sequenceA  #10 (line in Coconut source)
from prelude.Prettyprinter import SimpleDocStream  #11 (line in Coconut source)
from prelude.Prettyprinter import SimpleDoc  #11 (line in Coconut source)
from prelude.Prettyprinter import SText  #11 (line in Coconut source)
from prelude.Prettyprinter import SLine  #11 (line in Coconut source)
from prelude.Prettyprinter import SAnnPush  #11 (line in Coconut source)
from prelude.Prettyprinter import SAnnPop  #11 (line in Coconut source)


class _coconut_union_SimpleDocTree(_coconut.union_base):  #21 (line in Coconut source)
    """
    data SimpleDocTree ann
        = STEmpty | STText Text | STLine Int | STAnn ann (SimpleDocTree ann) | STConcat [SimpleDocTree ann]
    """  #25 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[STEmpty], _coconut.typing.Type[STText], _coconut.typing.Type[STLine], _coconut.typing.Type[STAnn], _coconut.typing.Type[STConcat]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SimpleDocTree]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('STEmpty', 'STText', 'STLine', 'STAnn', 'STConcat')  #21 (line in Coconut source)

    @_coconut_tco  #33 (line in Coconut source)
    def __fmap__(self: SimpleDocTree, func: _coconut.typing.Callable[[T.Any], T.Any]) -> SimpleDocTree:  # pyright: ignore[reportGeneralTypeIssues]  #33 (line in Coconut source)
        return _coconut_tail_call_of(reAnnotateST)(func, self)  #36 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #21 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SimpleDocTree = _coconut.class_named(_coconut_py_str('SimpleDocTree'))(_coconut_union_SimpleDocTree)  #21 (line in Coconut source)
class STEmpty(_coconut_union_SimpleDocTree, _coconut.collections.namedtuple("STEmpty", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

class STText(_coconut_union_SimpleDocTree, _coconut.NamedTuple("STText", [("text", 'str')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('text',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        text: str  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #27 (line in Coconut source)
class STLine(_coconut_union_SimpleDocTree, _coconut.NamedTuple("STLine", [("indent", 'int')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('indent',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        indent: int  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indent',))  #28 (line in Coconut source)
class STAnn(_coconut_union_SimpleDocTree, _coconut.NamedTuple("STAnn", [("ann", 'T.Any'), ("tree", 'SimpleDocTree')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('ann', 'tree')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        ann: T.Any  #29 (line in Coconut source)
        tree: SimpleDocTree  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann, tree,) = _coconut.data_field_getters(2)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ann', 'tree'))  #29 (line in Coconut source)
class STConcat(_coconut_union_SimpleDocTree, _coconut.NamedTuple("STConcat", [("trees", 'T.Tuple[SimpleDocTree, ...]')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('trees',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        trees: T.Tuple[SimpleDocTree, ...]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (trees,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('trees',))  #30 (line in Coconut source)

if TYPE_CHECKING:  #21 (line in Coconut source)
    SimpleDocTree: _coconut.typing.TypeAlias = STEmpty | STText | STLine | STAnn | STConcat  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_SimpleDocTree.__union_variants__ = (STEmpty, STText, STLine, STAnn, STConcat)  #21 (line in Coconut source)
    _coconut_union_SimpleDocTree.__union__ = _coconut_union_SimpleDocTree  #21 (line in Coconut source)
    SimpleDocTree = _coconut_union_SimpleDocTree  #21 (line in Coconut source)

def _concat(trees: T.Any) -> SimpleDocTree:  #39 (line in Coconut source)
    """The trees in a reversed cons list, in order."""  #40 (line in Coconut source)
    _coconut_where_in_order_0 = ((tuple)([_coconut_obj[0] for _coconut_obj in (takewhile)(bool, (iterate)(_coconut.operator.itemgetter((1)), trees))]))[  #48 (line in Coconut source)
        ::-1]  #49 (line in Coconut source)


    return (  #41 (line in Coconut source)
        STEmpty()  #42 (line in Coconut source)
        if not _coconut_where_in_order_0 else  #43 (line in Coconut source)
        _coconut_where_in_order_0[0]  #44 (line in Coconut source)
        if len(_coconut_where_in_order_0) == 1  #45 (line in Coconut source)
        else STConcat(_coconut_where_in_order_0))  #46 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_concat)  #39 (line in Coconut source)


if TYPE_CHECKING:  #53 (line in Coconut source)
    def _grow(opened: T.Any, elem: SimpleDoc) -> T.Any:  #53 (line in Coconut source)
        """Adds elem to the tree: opened is a cons list of the (annotation, trees) being filled in, innermost first."""  #53 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, SText, 'SText', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SLine, 'SLine', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, SAnnPush, 'SAnnPush', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, SAnnPop, 'SAnnPop', 0)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((opened,)))  #56 (line in Coconut source)
        _coconut_case_item_0 = opened  #56 (line in Coconut source)
        if _coconut.isinstance(elem, SText) and _coconut.bool():  #56 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #56 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #56 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #56 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #56 (line in Coconut source)
            _coconut_case_ann_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
            _coconut_case_trees_0 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
            _coconut_case_outer_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(SText)(elem))[0]  #56 (line in Coconut source)
            return ((_coconut_case_ann_0, (STText(text), _coconut_case_trees_0)), _coconut_case_outer_0)  #56 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((opened,)))  #57 (line in Coconut source)
        _coconut_case_item_2 = opened  #57 (line in Coconut source)
        if _coconut.isinstance(elem, SLine) and _coconut.bool():  #57 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #57 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #57 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #57 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #57 (line in Coconut source)
            _coconut_case_ann_1 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
            _coconut_case_trees_1 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
            _coconut_case_outer_1 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
            indent = _coconut.data_fields_tuple(_coconut.fields_of(SLine)(elem))[0]  #57 (line in Coconut source)
            return ((_coconut_case_ann_1, (STLine(indent), _coconut_case_trees_1)), _coconut_case_outer_1)  #57 (line in Coconut source)
        if _coconut.isinstance(elem, SAnnPush):  #58 (line in Coconut source)
            _coconut_case_ann_2 = _coconut.data_fields_tuple(_coconut.fields_of(SAnnPush)(elem))[0]  #58 (line in Coconut source)
            return ((_coconut_case_ann_2, ()), opened)  #58 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((opened,)))  #59 (line in Coconut source)
        _coconut_case_item_4 = opened  #59 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(SAnnPop, _coconut.typing.cast(SAnnPop, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #59 (line in Coconut source)
        if _coconut.is_instance(elem, _coconut_case_instance_0) and _coconut.bool():  #59 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #59 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #59 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #59 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #59 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #59 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #59 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #59 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #59 (line in Coconut source)
            _coconut_case_ann_3 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
            inside = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
            outer_ann = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
            _coconut_case_trees_2 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
            _coconut_case_outer_2 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
            return ((outer_ann, (STAnn(_coconut_case_ann_3, _concat(inside)), _coconut_case_trees_2)), _coconut_case_outer_2)  #60 (line in Coconut source)
        raise ValueError("treeForm: an annotation ended that hadn't started")  #62 (line in Coconut source)


else:  #53 (line in Coconut source)
    @_coconut_match_params('2 opened, elem', {"opened": 'T.Any', "elem": 'SimpleDoc', "return": 'T.Any'})  #53 (line in Coconut source)
    def _grow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
        """Adds elem to the tree: opened is a cons list of the (annotation, trees) being filled in, innermost first."""  #53 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #53 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if not TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #56 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #56 (line in Coconut source)
                if _coconut_match_args_len == 2:  #56 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #56 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #56 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut.isinstance(_coconut_match_temp_1, SText if TYPE_CHECKING or _coconut_type(SText) is _coconut_type else _coconut_checkable(SText))):  #56 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0[0]  #56 (line in Coconut source)
                        _coconut_match_set_name_outer = _coconut_match_temp_0[1]  #56 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, SText, 'SText', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2) and (_coconut_match_temp_3 is not None):  #56 (line in Coconut source)
                            _coconut_match_set_name_ann = _coconut_match_temp_2[0]  #56 (line in Coconut source)
                            _coconut_match_set_name_trees = _coconut_match_temp_2[1]  #56 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_3[0]  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_0 = True  #56 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #56 (line in Coconut source)
                            _coconut_match_check_0 = None  #56 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, SText, 'SText', 1, ())  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    ann = _coconut_match_set_name_ann  #56 (line in Coconut source)
                    trees = _coconut_match_set_name_trees  #56 (line in Coconut source)
                    outer = _coconut_match_set_name_outer  #56 (line in Coconut source)
                    text = _coconut_match_set_name_text  #56 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #56 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(((ann, trees), outer), SText(text))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #56 (line in Coconut source)

                    return ((ann, (STText(text), trees)), outer)  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #57 (line in Coconut source)
                if _coconut_match_args_len == 2:  #57 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #57 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2) and (_coconut.isinstance(_coconut_match_temp_5, SLine if TYPE_CHECKING or _coconut_type(SLine) is _coconut_type else _coconut_checkable(SLine))):  #57 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4[0]  #57 (line in Coconut source)
                        _coconut_match_set_name_outer = _coconut_match_temp_4[1]  #57 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, SLine, 'SLine', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2) and (_coconut_match_temp_7 is not None):  #57 (line in Coconut source)
                            _coconut_match_set_name_ann = _coconut_match_temp_6[0]  #57 (line in Coconut source)
                            _coconut_match_set_name_trees = _coconut_match_temp_6[1]  #57 (line in Coconut source)
                            _coconut_match_set_name_indent = _coconut_match_temp_7[0]  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_0 = True  #57 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #57 (line in Coconut source)
                            _coconut_match_check_0 = None  #57 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_5, SLine, 'SLine', 1, ())  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    ann = _coconut_match_set_name_ann  #57 (line in Coconut source)
                    trees = _coconut_match_set_name_trees  #57 (line in Coconut source)
                    outer = _coconut_match_set_name_outer  #57 (line in Coconut source)
                    indent = _coconut_match_set_name_indent  #57 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #57 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(((ann, trees), outer), SLine(indent))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)

                    return ((ann, (STLine(indent), trees)), outer)  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("opened" not in _coconut_match_kwargs):  #58 (line in Coconut source)
                _coconut_match_set_name_opened = _coconut_match_args[0]  #58 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, SAnnPush if TYPE_CHECKING or _coconut_type(SAnnPush) is _coconut_type else _coconut_checkable(SAnnPush)):  #58 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, SAnnPush, 'SAnnPush', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #58 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_9[0]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #58 (line in Coconut source)
                        _coconut_match_check_0 = None  #58 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, SAnnPush, 'SAnnPush', 1, ())  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                opened = _coconut_match_set_name_opened  #58 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #58 (line in Coconut source)

                return ((ann, ()), opened)  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #59 (line in Coconut source)
                if _coconut_match_args_len == 2:  #59 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #59 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #59 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2) and (_coconut.isinstance(_coconut_match_temp_11, SAnnPop if TYPE_CHECKING or _coconut_type(SAnnPop) is _coconut_type else _coconut_checkable(SAnnPop))):  #59 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10[0]  #59 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_10[1]  #59 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_11, SAnnPop, 'SAnnPop', 0)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2) and ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2) and (_coconut_match_temp_14 is not None):  #59 (line in Coconut source)
                            _coconut_match_set_name_ann = _coconut_match_temp_12[0]  #59 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_12[1]  #59 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_13[0]  #59 (line in Coconut source)
                            _coconut_match_set_name_outer = _coconut_match_temp_13[1]  #59 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2):  #59 (line in Coconut source)
                                _coconut_match_set_name_outer_ann = _coconut_match_temp_15[0]  #59 (line in Coconut source)
                                _coconut_match_set_name_trees = _coconut_match_temp_15[1]  #59 (line in Coconut source)
                                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                    _coconut_match_check_0 = True  #59 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #59 (line in Coconut source)
                            _coconut_match_check_0 = None  #59 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_11, SAnnPop, 'SAnnPop', 0, ())  #59 (line in Coconut source)
                if _coconut_match_check_0:  #59 (line in Coconut source)
                    ann = _coconut_match_set_name_ann  #59 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #59 (line in Coconut source)
                    outer_ann = _coconut_match_set_name_outer_ann  #59 (line in Coconut source)
                    trees = _coconut_match_set_name_trees  #59 (line in Coconut source)
                    outer = _coconut_match_set_name_outer  #59 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #59 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(((ann, inside), ((outer_ann, trees), outer)), SAnnPop())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #59 (line in Coconut source)

                    return ((outer_ann, (STAnn(ann, _concat(inside)), trees)), outer)  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 2:  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)

                raise ValueError("treeForm: an annotation ended that hadn't started")  #62 (line in Coconut source)



        if not _coconut_match_check_0:  #53 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _grow', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #53 (line in Coconut source)




@_coconut_tco  #65 (line in Coconut source)
def treeForm(stream: SimpleDocStream) -> SimpleDocTree:  #65 (line in Coconut source)
    """
    treeForm :: SimpleDocStream ann -> SimpleDocTree ann
    """  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #69 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        if TYPE_CHECKING:  #69 (line in Coconut source)
            _coconut_match_set_name_trees = _coconut.unmatched  #69 (line in Coconut source)
            trees = _coconut.unmatched  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (((_, trees), _))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_args[0]  #69 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2)):  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (((_, trees), _))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_temp_16[0]  #69 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2)):  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (((_, trees), _))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
        _coconut_match_set_name_trees = _coconut_match_temp_17[1]  #69 (line in Coconut source)
        if _coconut_match_kwargs:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (((_, trees), _))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
        trees = _coconut_match_set_name_trees  #69 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #69 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((_, trees), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #69 (line in Coconut source)
        return _coconut_tail_call_of(_concat)(trees)  #69 (line in Coconut source)

    return _coconut_tail_call_of(((_coconut_lambda_0)))(reduce(_grow, stream, ((None, ()), ())))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(treeForm)  #65 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    def alterAnnotationsST(func: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]], tree: SimpleDocTree) -> SimpleDocTree:  #72 (line in Coconut source)
        """
    alterAnnotationsST :: (ann -> [ann']) -> SimpleDocTree ann -> SimpleDocTree ann'
    """  #72 (line in Coconut source)

        if _coconut.isinstance(tree, STConcat):  #78 (line in Coconut source)
            trees = tree.trees  #77 (line in Coconut source)
            return STConcat(  #77 (line in Coconut source)
                tuple((alterAnnotationsST(func, tree) for tree in trees)))  #78 (line in Coconut source)
        if _coconut.isinstance(tree, STAnn):  #80 (line in Coconut source)
            ann = tree.ann  #80 (line in Coconut source)
            _coconut_case_tree_0 = tree.tree  #80 (line in Coconut source)
            return reduce(  #81 (line in Coconut source)
                lambda inside, new: STAnn(new, inside),  #82 (line in Coconut source)
                reversed(func(ann)),  #83 (line in Coconut source)
                alterAnnotationsST(func, _coconut_case_tree_0))  #84 (line in Coconut source)
        return tree  #86 (line in Coconut source)


else:  #72 (line in Coconut source)
    @_coconut_match_params('0 func, tree', {"func": '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]]', "tree": 'SimpleDocTree', "return": 'SimpleDocTree'})  #72 (line in Coconut source)
    def alterAnnotationsST(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
        """
    alterAnnotationsST :: (ann -> [ann']) -> SimpleDocTree ann -> SimpleDocTree ann'
    """  #72 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #72 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
        if not _coconut_match_check_1:  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #77 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #77 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, STConcat):  #77 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is STConcat and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, STConcat, 'STConcat', 1)  #77 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #77 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_19[0]  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                func = _coconut_match_set_name_func  #77 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #77 (line in Coconut source)

                return STConcat(  #77 (line in Coconut source)
                    tuple((alterAnnotationsST(func, tree) for tree in trees)))  #78 (line in Coconut source)

        if not _coconut_match_check_1:  #80 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #80 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, STAnn):  #80 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is STAnn and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, STAnn, 'STAnn', 2)  #80 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_21[0]  #80 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_21[1]  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_1 = True  #80 (line in Coconut source)
            if _coconut_match_check_1:  #80 (line in Coconut source)
                func = _coconut_match_set_name_func  #80 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #80 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #80 (line in Coconut source)

                return reduce(  #81 (line in Coconut source)
                    lambda inside, new: STAnn(new, inside),  #82 (line in Coconut source)
                    reversed(func(ann)),  #83 (line in Coconut source)
                    alterAnnotationsST(func, tree))  #84 (line in Coconut source)

        if not _coconut_match_check_1:  #86 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tree" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tree")  #86 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_22  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_1 = True  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #86 (line in Coconut source)

                return tree  #86 (line in Coconut source)



        if _coconut_match_check_1 is False:  #72 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def alterAnnotationsST', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




@_coconut_tco  #89 (line in Coconut source)
def reAnnotateST(func: _coconut.typing.Callable[[T.Any], T.Any], tree: SimpleDocTree) -> SimpleDocTree:  #89 (line in Coconut source)
    """
    reAnnotateST :: (ann -> ann') -> SimpleDocTree ann -> SimpleDocTree ann'
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotationsST)(lambda ann: (func(ann),), tree)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reAnnotateST)  #89 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def unAnnotateST(tree: SimpleDocTree) -> SimpleDocTree:  #96 (line in Coconut source)
    """
    unAnnotateST :: SimpleDocTree ann -> SimpleDocTree xxx
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotationsST)(const(()), tree)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unAnnotateST)  #96 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def renderSimplyDecorated(text: _coconut.typing.Callable[[str], T.Any], inside: _coconut.typing.Callable[[T.Any, T.Any], T.Any], tree: SimpleDocTree) -> T.Any:  #103 (line in Coconut source)
        """
    renderSimplyDecorated :: Monoid out => (Text -> out) -> (ann -> out -> out) -> SimpleDocTree ann -> out
    -- with inside(ann, out) for what's annotated:
    --  renderSimplyDecorated(ident, (tag, x) => f"<{tag}>{x}</{tag}>", tree)
    """  #103 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #103 (line in Coconut source)
            if _coconut.isinstance(tree, STEmpty) or _coconut.isinstance(tree, STText) or _coconut.isinstance(tree, STLine) or _coconut.isinstance(tree, STAnn) or _coconut.isinstance(tree, STConcat):  #103 (line in Coconut source)
                pass  #103 (line in Coconut source)
            else:  #103 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #103 (line in Coconut source)
        if _coconut.isinstance(tree, STEmpty):  #114 (line in Coconut source)
            return text("")  #114 (line in Coconut source)
        if _coconut.isinstance(tree, STText):  #115 (line in Coconut source)
            string = tree.text  #115 (line in Coconut source)
            return text(string)  #115 (line in Coconut source)
        if _coconut.isinstance(tree, STLine):  #116 (line in Coconut source)
            indent = tree.indent  #116 (line in Coconut source)
            return text("\n" + " " * indent)  #116 (line in Coconut source)
        if _coconut.isinstance(tree, STAnn):  #117 (line in Coconut source)
            ann = tree.ann  #117 (line in Coconut source)
            _coconut_case_tree_1 = tree.tree  #117 (line in Coconut source)
            return inside(  #117 (line in Coconut source)
                ann, renderSimplyDecorated(text, inside, _coconut_case_tree_1))  #118 (line in Coconut source)
        if _coconut.isinstance(tree, STConcat):  #121 (line in Coconut source)
            trees = tree.trees  #120 (line in Coconut source)
            return mconcat(  #120 (line in Coconut source)
                [renderSimplyDecorated(text, inside, tree) for tree in trees])  #121 (line in Coconut source)


        raise _coconut.NotImplementedError  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('3 text, inside, tree', {"text": '_coconut.typing.Callable[[str], T.Any]', "inside": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "tree": 'SimpleDocTree', "return": 'T.Any'})  #103 (line in Coconut source)
    def renderSimplyDecorated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        """
    renderSimplyDecorated :: Monoid out => (Text -> out) -> (ann -> out -> out) -> SimpleDocTree ann -> out
    -- with inside(ann, out) for what's annotated:
    --  renderSimplyDecorated(ident, (tag, x) => f"<{tag}>{x}</{tag}>", tree)
    """  #103 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        if not _coconut_match_check_2:  #114 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs):  #114 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, STEmpty):  #114 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is STEmpty and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, STEmpty, 'STEmpty', 0)  #114 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_2 = True  #114 (line in Coconut source)
            if _coconut_match_check_2:  #114 (line in Coconut source)
                text = _coconut_match_set_name_text  #114 (line in Coconut source)

                return _coconut_tail_call_of(text)("")  #114 (line in Coconut source)

        if not _coconut_match_check_2:  #115 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, STText):  #115 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is STText and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, STText, 'STText', 1)  #115 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_string = _coconut_match_temp_26[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_2 = True  #115 (line in Coconut source)
            if _coconut_match_check_2:  #115 (line in Coconut source)
                text = _coconut_match_set_name_text  #115 (line in Coconut source)
                string = _coconut_match_set_name_string  #115 (line in Coconut source)

                return _coconut_tail_call_of(text)(string)  #115 (line in Coconut source)

        if not _coconut_match_check_2:  #116 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #116 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, STLine):  #116 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is STLine and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, STLine, 'STLine', 1)  #116 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_indent = _coconut_match_temp_28[0]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_2 = True  #116 (line in Coconut source)
            if _coconut_match_check_2:  #116 (line in Coconut source)
                text = _coconut_match_set_name_text  #116 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #116 (line in Coconut source)

                return _coconut_tail_call_of(text)("\n" + " " * indent)  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #117 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs) and ("inside" not in _coconut_match_kwargs):  #117 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #117 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_args[1]  #117 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2]  #117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, STAnn):  #117 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is STAnn and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, STAnn, 'STAnn', 2)  #117 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #117 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_30[0]  #117 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_30[1]  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_2 = True  #117 (line in Coconut source)
            if _coconut_match_check_2:  #117 (line in Coconut source)
                text = _coconut_match_set_name_text  #117 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #117 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #117 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #117 (line in Coconut source)

                return _coconut_tail_call_of(inside)(  #117 (line in Coconut source)
                    ann, renderSimplyDecorated(text, inside, tree))  #118 (line in Coconut source)

        if not _coconut_match_check_2:  #120 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs) and ("inside" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_args[1]  #120 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, STConcat):  #120 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is STConcat and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, STConcat, 'STConcat', 1)  #120 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_32[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_2 = True  #120 (line in Coconut source)
            if _coconut_match_check_2:  #120 (line in Coconut source)
                text = _coconut_match_set_name_text  #120 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #120 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #120 (line in Coconut source)

                return _coconut_tail_call_of(mconcat)(  #120 (line in Coconut source)
                    [renderSimplyDecorated(text, inside, tree) for tree in trees])  #121 (line in Coconut source)



        if _coconut_match_check_2 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def renderSimplyDecorated', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)




if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def renderSimplyDecoratedA(text: _coconut.typing.Callable[[str], T.Any], inside: _coconut.typing.Callable[[T.Any, T.Any], T.Any], tree: SimpleDocTree) -> T.Any:  #125 (line in Coconut source)
        """
    renderSimplyDecoratedA :: (Applicative f, Monoid out) => (Text -> f out) -> (ann -> f out -> f out) -> SimpleDocTree ann -> f out
    -- renderSimplyDecorated with effects
    """  #125 (line in Coconut source)

        if _coconut.isinstance(tree, STAnn):  #135 (line in Coconut source)
            ann = tree.ann  #135 (line in Coconut source)
            _coconut_case_tree_2 = tree.tree  #135 (line in Coconut source)
            return inside(  #135 (line in Coconut source)
                ann, renderSimplyDecoratedA(text, inside, _coconut_case_tree_2))  #136 (line in Coconut source)
        if _coconut.isinstance(tree, STConcat):  #139 (line in Coconut source)
            trees = tree.trees  #138 (line in Coconut source)
            return ((fmap)(mconcat,  #140 (line in Coconut source)
                sequenceA([renderSimplyDecoratedA(text, inside, tree) for tree in trees])))  #139 (line in Coconut source)
        return renderSimplyDecorated(text, inside, tree)  #142 (line in Coconut source)


else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('0 text, inside, tree', {"text": '_coconut.typing.Callable[[str], T.Any]', "inside": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "tree": 'SimpleDocTree', "return": 'T.Any'})  #125 (line in Coconut source)
    def renderSimplyDecoratedA(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """
    renderSimplyDecoratedA :: (Applicative f, Monoid out) => (Text -> f out) -> (ann -> f out -> f out) -> SimpleDocTree ann -> f out
    -- renderSimplyDecorated with effects
    """  #125 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not _coconut_match_check_3:  #135 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs) and ("inside" not in _coconut_match_kwargs):  #135 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #135 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_args[1]  #135 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2]  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, STAnn):  #135 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is STAnn and _coconut.len(_coconut_match_temp_33) == 2 else _coconut_match_data_fields(_coconut_match_temp_33, STAnn, 'STAnn', 2)  #135 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #135 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_34[0]  #135 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_34[1]  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_3 = True  #135 (line in Coconut source)
            if _coconut_match_check_3:  #135 (line in Coconut source)
                text = _coconut_match_set_name_text  #135 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #135 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #135 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #135 (line in Coconut source)

                return _coconut_tail_call_of(inside)(  #135 (line in Coconut source)
                    ann, renderSimplyDecoratedA(text, inside, tree))  #136 (line in Coconut source)

        if not _coconut_match_check_3:  #138 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs) and ("inside" not in _coconut_match_kwargs):  #138 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #138 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_args[1]  #138 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2]  #138 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, STConcat):  #138 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is STConcat and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, STConcat, 'STConcat', 1)  #138 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #138 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_36[0]  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_3 = True  #138 (line in Coconut source)
            if _coconut_match_check_3:  #138 (line in Coconut source)
                text = _coconut_match_set_name_text  #138 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #138 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #138 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(mconcat,  #140 (line in Coconut source)
                    sequenceA([renderSimplyDecoratedA(text, inside, tree) for tree in trees]))  #139 (line in Coconut source)

        if not _coconut_match_check_3:  #142 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("inside" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tree" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #142 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("inside")  #142 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tree")  #142 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_37  #142 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_temp_38  #142 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_39  #142 (line in Coconut source)
                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                    _coconut_match_check_3 = True  #142 (line in Coconut source)
            if _coconut_match_check_3:  #142 (line in Coconut source)
                text = _coconut_match_set_name_text  #142 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #142 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #142 (line in Coconut source)

                return _coconut_tail_call_of(renderSimplyDecorated)(text, inside, tree)  #142 (line in Coconut source)



        if _coconut_match_check_3 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def renderSimplyDecoratedA', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




__all__ = [  #145 (line in Coconut source)
    "SimpleDocTree",  #146 (line in Coconut source)
    "STEmpty",  #147 (line in Coconut source)
    "STText",  #148 (line in Coconut source)
    "STLine",  #149 (line in Coconut source)
    "STAnn",  #150 (line in Coconut source)
    "STConcat",  #151 (line in Coconut source)
    "treeForm",  #152 (line in Coconut source)
    "alterAnnotationsST",  #153 (line in Coconut source)
    "reAnnotateST",  #154 (line in Coconut source)
    "unAnnotateST",  #155 (line in Coconut source)
    "renderSimplyDecorated",  #156 (line in Coconut source)
    "renderSimplyDecoratedA"]  #157 (line in Coconut source)
