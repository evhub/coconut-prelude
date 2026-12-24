#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x67da7f44

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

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
_coconut.class_named(_coconut_py_str('SimpleDocTree'))(_coconut_union_SimpleDocTree)  #21 (line in Coconut source)
class STEmpty(_coconut_union_SimpleDocTree, _coconut.collections.namedtuple("STEmpty", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

class STText(_coconut_union_SimpleDocTree, _coconut.typing.NamedTuple("STText", [("text", 'str')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('text',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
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
class STLine(_coconut_union_SimpleDocTree, _coconut.typing.NamedTuple("STLine", [("indent", 'int')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('indent',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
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
class STAnn(_coconut_union_SimpleDocTree, _coconut.typing.NamedTuple("STAnn", [("ann", 'T.Any'), ("tree", 'SimpleDocTree')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('ann', 'tree')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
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
class STConcat(_coconut_union_SimpleDocTree, _coconut.typing.NamedTuple("STConcat", [("trees", 'T.Tuple[SimpleDocTree, ...]')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('trees',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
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
    SimpleDocTree = STEmpty | STText | STLine | STAnn | STConcat  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_SimpleDocTree.__union_variants__ = (STEmpty, STText, STLine, STAnn, STConcat)  #21 (line in Coconut source)
    _coconut_union_SimpleDocTree.__union__ = _coconut_union_SimpleDocTree  #21 (line in Coconut source)
    SimpleDocTree = _coconut_union_SimpleDocTree  #21 (line in Coconut source)

def _concat(trees: T.Any) -> SimpleDocTree:  #39 (line in Coconut source)
    """The trees in a reversed cons list, in order."""  #40 (line in Coconut source)
    _coconut_where_in_order_0 = ((tuple)((map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, (iterate)(_coconut.operator.itemgetter((1)), trees)))))[  #42 (line in Coconut source)
        ::-1]  #43 (line in Coconut source)


    return STEmpty() if not _coconut_where_in_order_0 else _coconut_where_in_order_0[0] if len(_coconut_where_in_order_0) == 1 else STConcat(_coconut_where_in_order_0)  #41 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_concat)  #39 (line in Coconut source)


if TYPE_CHECKING:  #47 (line in Coconut source)
    def _grow(opened: T.Any, elem: SimpleDoc) -> T.Any:  #47 (line in Coconut source)
        """Adds elem to the tree: opened is a cons list of the (annotation, trees) being filled in, innermost first."""  #47 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, SText, 'SText', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SLine, 'SLine', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, SAnnPush, 'SAnnPush', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, SAnnPop, 'SAnnPop', 0)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        _coconut_case_item_0 = opened  #50 (line in Coconut source)
        if _coconut.isinstance(elem, SText) and _coconut.bool():  #50 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #50 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #50 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #50 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #50 (line in Coconut source)
            _coconut_case_ann_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
            _coconut_case_trees_0 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
            _coconut_case_outer_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
            text = _coconut.fields_of(SText)(elem)[0]  #50 (line in Coconut source)
            return ((_coconut_case_ann_0, (STText(text), _coconut_case_trees_0)), _coconut_case_outer_0)  #50 (line in Coconut source)
        _coconut_case_item_2 = opened  #51 (line in Coconut source)
        if _coconut.isinstance(elem, SLine) and _coconut.bool():  #51 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #51 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #51 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #51 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #51 (line in Coconut source)
            _coconut_case_ann_1 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            _coconut_case_trees_1 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            _coconut_case_outer_1 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            indent = _coconut.fields_of(SLine)(elem)[0]  #51 (line in Coconut source)
            return ((_coconut_case_ann_1, (STLine(indent), _coconut_case_trees_1)), _coconut_case_outer_1)  #51 (line in Coconut source)
        if _coconut.isinstance(elem, SAnnPush):  #52 (line in Coconut source)
            _coconut_case_ann_2 = _coconut.fields_of(SAnnPush)(elem)[0]  #52 (line in Coconut source)
            return ((_coconut_case_ann_2, ()), opened)  #52 (line in Coconut source)
        _coconut_case_item_4 = opened  #53 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(SAnnPop, _coconut.typing.cast(SAnnPop, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #53 (line in Coconut source)
        if _coconut.is_instance(elem, _coconut_case_instance_0) and _coconut.bool():  #53 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #53 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #53 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #53 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #53 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #53 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #53 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #53 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #53 (line in Coconut source)
            _coconut_case_ann_3 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            inside = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            outer_ann = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            _coconut_case_trees_2 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            _coconut_case_outer_2 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            return ((outer_ann, (STAnn(_coconut_case_ann_3, _concat(inside)), _coconut_case_trees_2)), _coconut_case_outer_2)  #54 (line in Coconut source)
        raise ValueError("treeForm: an annotation ended that hadn't started")  #56 (line in Coconut source)


else:  #47 (line in Coconut source)
    @_coconut_match_params('2 opened, elem', {"opened": 'T.Any', "elem": 'SimpleDoc', "return": 'T.Any'})  #47 (line in Coconut source)
    def _grow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)
        """Adds elem to the tree: opened is a cons list of the (annotation, trees) being filled in, innermost first."""  #47 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #47 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if _coconut_match_args_len == 2:  #50 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #50 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #50 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut.isinstance(_coconut_match_temp_1, SText)):  #50 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0[0]  #50 (line in Coconut source)
                    _coconut_match_set_name_outer = _coconut_match_temp_0[1]  #50 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, SText, 'SText', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2) and (_coconut_match_temp_3 is not None):  #50 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_2[0]  #50 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_2[1]  #50 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_3[0]  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #50 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #50 (line in Coconut source)
                outer = _coconut_match_set_name_outer  #50 (line in Coconut source)
                text = _coconut_match_set_name_text  #50 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #50 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _grow:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)

                return ((ann, (STText(text), trees)), outer)  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if not TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 2 else -1  #51 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #51 (line in Coconut source)
                if _coconut_match_args_len == 2:  #51 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #51 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2) and (_coconut.isinstance(_coconut_match_temp_5, SLine)):  #51 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4[0]  #51 (line in Coconut source)
                        _coconut_match_set_name_outer = _coconut_match_temp_4[1]  #51 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, SLine, 'SLine', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2) and (_coconut_match_temp_7 is not None):  #51 (line in Coconut source)
                            _coconut_match_set_name_ann = _coconut_match_temp_6[0]  #51 (line in Coconut source)
                            _coconut_match_set_name_trees = _coconut_match_temp_6[1]  #51 (line in Coconut source)
                            _coconut_match_set_name_indent = _coconut_match_temp_7[0]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_0 = True  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    ann = _coconut_match_set_name_ann  #51 (line in Coconut source)
                    trees = _coconut_match_set_name_trees  #51 (line in Coconut source)
                    outer = _coconut_match_set_name_outer  #51 (line in Coconut source)
                    indent = _coconut_match_set_name_indent  #51 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #51 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _grow:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)

                    return ((ann, (STLine(indent), trees)), outer)  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("opened" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                _coconut_match_set_name_opened = _coconut_match_args[0]  #52 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, SAnnPush):  #52 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, SAnnPush, 'SAnnPush', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_9[0]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                opened = _coconut_match_set_name_opened  #52 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #52 (line in Coconut source)

                return ((ann, ()), opened)  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #53 (line in Coconut source)
                if _coconut_match_args_len == 2:  #53 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #53 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #53 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2) and (_coconut.isinstance(_coconut_match_temp_11, SAnnPop)):  #53 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10[0]  #53 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_10[1]  #53 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_11, SAnnPop, 'SAnnPop', 0)  # type: _coconut_matched_fields  #53 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2) and ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2) and (_coconut_match_temp_14 is not None):  #53 (line in Coconut source)
                            _coconut_match_set_name_ann = _coconut_match_temp_12[0]  #53 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_12[1]  #53 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_13[0]  #53 (line in Coconut source)
                            _coconut_match_set_name_outer = _coconut_match_temp_13[1]  #53 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #53 (line in Coconut source)
                                _coconut_match_set_name_outer_ann = _coconut_match_temp_15[0]  #53 (line in Coconut source)
                                _coconut_match_set_name_trees = _coconut_match_temp_15[1]  #53 (line in Coconut source)
                                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                    _coconut_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)
                    ann = _coconut_match_set_name_ann  #53 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #53 (line in Coconut source)
                    outer_ann = _coconut_match_set_name_outer_ann  #53 (line in Coconut source)
                    trees = _coconut_match_set_name_trees  #53 (line in Coconut source)
                    outer = _coconut_match_set_name_outer  #53 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #53 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _grow:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #53 (line in Coconut source)

                    return ((outer_ann, (STAnn(ann, _concat(inside)), trees)), outer)  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if _coconut_match_args_len == 2:  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)

                raise ValueError("treeForm: an annotation ended that hadn't started")  #56 (line in Coconut source)



        if _coconut_match_check_0 is False:  #47 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _grow:', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)




@_coconut_tco  #59 (line in Coconut source)
def treeForm(stream: SimpleDocStream) -> SimpleDocTree:  #59 (line in Coconut source)
    """
    treeForm :: SimpleDocStream ann -> SimpleDocTree ann
    """  #62 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #63 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
        _coconut_match_check_1 = False  #63 (line in Coconut source)
        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_match_set_name_trees = _coconut_sentinel  #63 (line in Coconut source)
            trees = _coconut_sentinel  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        if _coconut_match_args_len == 1:  #63 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[0]  #63 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #63 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_temp_16[0]  #63 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #63 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_match_temp_17[1]  #63 (line in Coconut source)
                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                        _coconut_match_check_1 = True  #63 (line in Coconut source)
        if _coconut_match_check_1:  #63 (line in Coconut source)
            trees = _coconut_match_set_name_trees  #63 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #63 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'reduce(_grow, stream, ((None, ()), ())) |> (def (((_, trees), _)) => _concat(trees))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #63 (line in Coconut source)
        if _coconut_match_check_1 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('reduce(_grow, stream, ((None, ()), ())) |> (def (((_, trees), _)) => _concat(trees))', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)
        return _coconut_tail_call_of(_concat)(trees)  #63 (line in Coconut source)

    return _coconut_tail_call_of(((_coconut_lambda_0)))(reduce(_grow, stream, ((None, ()), ())))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(treeForm)  #59 (line in Coconut source)


if TYPE_CHECKING:  #66 (line in Coconut source)
    def alterAnnotationsST(func: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]], tree: SimpleDocTree) -> SimpleDocTree:  #66 (line in Coconut source)
        """
    alterAnnotationsST :: (ann -> [ann']) -> SimpleDocTree ann -> SimpleDocTree ann'
    """  #66 (line in Coconut source)

        if _coconut.isinstance(tree, STConcat):  #72 (line in Coconut source)
            trees = tree.trees  #71 (line in Coconut source)
            return STConcat(  #71 (line in Coconut source)
                tuple((alterAnnotationsST(func, tree) for tree in trees)))  #72 (line in Coconut source)
        if _coconut.isinstance(tree, STAnn):  #74 (line in Coconut source)
            ann = tree.ann  #74 (line in Coconut source)
            _coconut_case_tree_0 = tree.tree  #74 (line in Coconut source)
            return reduce(  #75 (line in Coconut source)
                lambda inside, new: STAnn(new, inside),  #76 (line in Coconut source)
                reversed(func(ann)),  #77 (line in Coconut source)
                alterAnnotationsST(func, _coconut_case_tree_0))  #78 (line in Coconut source)
        return tree  #80 (line in Coconut source)


else:  #66 (line in Coconut source)
    @_coconut_match_params('0 func, tree', {"func": '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]]', "tree": 'SimpleDocTree', "return": 'SimpleDocTree'})  #66 (line in Coconut source)
    def alterAnnotationsST(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)
        """
    alterAnnotationsST :: (ann -> [ann']) -> SimpleDocTree ann -> SimpleDocTree ann'
    """  #66 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #66 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
        if not _coconut_match_check_2:  #71 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #71 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #71 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, STConcat):  #71 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is STConcat and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, STConcat, 'STConcat', 1)  #71 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #71 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_19[0]  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_2 = True  #71 (line in Coconut source)
            if _coconut_match_check_2:  #71 (line in Coconut source)
                func = _coconut_match_set_name_func  #71 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #71 (line in Coconut source)

                return STConcat(  #71 (line in Coconut source)
                    tuple((alterAnnotationsST(func, tree) for tree in trees)))  #72 (line in Coconut source)

        if not _coconut_match_check_2:  #74 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #74 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #74 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, STAnn):  #74 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is STAnn and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, STAnn, 'STAnn', 2)  #74 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #74 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_21[0]  #74 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_21[1]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_2 = True  #74 (line in Coconut source)
            if _coconut_match_check_2:  #74 (line in Coconut source)
                func = _coconut_match_set_name_func  #74 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #74 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #74 (line in Coconut source)

                return reduce(  #75 (line in Coconut source)
                    lambda inside, new: STAnn(new, inside),  #76 (line in Coconut source)
                    reversed(func(ann)),  #77 (line in Coconut source)
                    alterAnnotationsST(func, tree))  #78 (line in Coconut source)

        if not _coconut_match_check_2:  #80 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tree" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tree")  #80 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_22  #80 (line in Coconut source)
                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                    _coconut_match_check_2 = True  #80 (line in Coconut source)
            if _coconut_match_check_2:  #80 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #80 (line in Coconut source)

                return tree  #80 (line in Coconut source)



        if _coconut_match_check_2 is False:  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def alterAnnotationsST:', _coconut_match_args, _coconut_match_kwargs)  #66 (line in Coconut source)




@_coconut_tco  #83 (line in Coconut source)
def reAnnotateST(func: _coconut.typing.Callable[[T.Any], T.Any], tree: SimpleDocTree) -> SimpleDocTree:  #83 (line in Coconut source)
    """
    reAnnotateST :: (ann -> ann') -> SimpleDocTree ann -> SimpleDocTree ann'
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotationsST)(lambda ann: (func(ann),), tree)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reAnnotateST)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def unAnnotateST(tree: SimpleDocTree) -> SimpleDocTree:  #90 (line in Coconut source)
    """
    unAnnotateST :: SimpleDocTree ann -> SimpleDocTree xxx
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotationsST)(const(()), tree)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unAnnotateST)  #90 (line in Coconut source)


if TYPE_CHECKING:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def renderSimplyDecorated(text: _coconut.typing.Callable[[str], T.Any], inside: _coconut.typing.Callable[[T.Any, T.Any], T.Any], tree: SimpleDocTree) -> T.Any:  #97 (line in Coconut source)
        """
    renderSimplyDecorated :: Monoid out => (Text -> out) -> (ann -> out -> out) -> SimpleDocTree ann -> out
    -- with inside(ann, out) for what's annotated:
    --  renderSimplyDecorated(ident, (tag, x) => f"<{tag}>{x}</{tag}>", tree)
    """  #97 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #97 (line in Coconut source)
            if _coconut.isinstance(tree, STEmpty) or _coconut.isinstance(tree, STText) or _coconut.isinstance(tree, STLine) or _coconut.isinstance(tree, STAnn) or _coconut.isinstance(tree, STConcat):  #97 (line in Coconut source)
                pass  #97 (line in Coconut source)
            else:  #97 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #97 (line in Coconut source)
        if _coconut.isinstance(tree, STEmpty):  #108 (line in Coconut source)
            return text("")  #108 (line in Coconut source)
        if _coconut.isinstance(tree, STText):  #109 (line in Coconut source)
            string = tree.text  #109 (line in Coconut source)
            return text(string)  #109 (line in Coconut source)
        if _coconut.isinstance(tree, STLine):  #110 (line in Coconut source)
            indent = tree.indent  #110 (line in Coconut source)
            return text("\n" + " " * indent)  #110 (line in Coconut source)
        if _coconut.isinstance(tree, STAnn):  #111 (line in Coconut source)
            ann = tree.ann  #111 (line in Coconut source)
            _coconut_case_tree_1 = tree.tree  #111 (line in Coconut source)
            return inside(  #111 (line in Coconut source)
                ann, renderSimplyDecorated(text, inside, _coconut_case_tree_1))  #112 (line in Coconut source)
        if _coconut.isinstance(tree, STConcat):  #115 (line in Coconut source)
            trees = tree.trees  #114 (line in Coconut source)
            return mconcat(  #114 (line in Coconut source)
                [renderSimplyDecorated(text, inside, tree) for tree in trees])  #115 (line in Coconut source)


        raise _coconut.NotImplementedError  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params('3 text, inside, tree', {"text": '_coconut.typing.Callable[[str], T.Any]', "inside": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "tree": 'SimpleDocTree', "return": 'T.Any'})  #102 (line in Coconut source)
    def renderSimplyDecorated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
        """
    renderSimplyDecorated :: Monoid out => (Text -> out) -> (ann -> out -> out) -> SimpleDocTree ann -> out
    -- with inside(ann, out) for what's annotated:
    --  renderSimplyDecorated(ident, (tag, x) => f"<{tag}>{x}</{tag}>", tree)
    """  #97 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        if not _coconut_match_check_3:  #108 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs):  #108 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #108 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, STEmpty):  #108 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is STEmpty and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, STEmpty, 'STEmpty', 0)  #108 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_3 = True  #108 (line in Coconut source)
            if _coconut_match_check_3:  #108 (line in Coconut source)
                text = _coconut_match_set_name_text  #108 (line in Coconut source)

                return _coconut_tail_call_of(text)("")  #108 (line in Coconut source)

        if not _coconut_match_check_3:  #109 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs):  #109 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #109 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, STText):  #109 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is STText and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, STText, 'STText', 1)  #109 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #109 (line in Coconut source)
                        _coconut_match_set_name_string = _coconut_match_temp_26[0]  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_3 = True  #109 (line in Coconut source)
            if _coconut_match_check_3:  #109 (line in Coconut source)
                text = _coconut_match_set_name_text  #109 (line in Coconut source)
                string = _coconut_match_set_name_string  #109 (line in Coconut source)

                return _coconut_tail_call_of(text)(string)  #109 (line in Coconut source)

        if not _coconut_match_check_3:  #110 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs):  #110 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, STLine):  #110 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is STLine and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, STLine, 'STLine', 1)  #110 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #110 (line in Coconut source)
                        _coconut_match_set_name_indent = _coconut_match_temp_28[0]  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_3 = True  #110 (line in Coconut source)
            if _coconut_match_check_3:  #110 (line in Coconut source)
                text = _coconut_match_set_name_text  #110 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #110 (line in Coconut source)

                return _coconut_tail_call_of(text)("\n" + " " * indent)  #110 (line in Coconut source)

        if not _coconut_match_check_3:  #111 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs) and ("inside" not in _coconut_match_kwargs):  #111 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_args[1]  #111 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, STAnn):  #111 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is STAnn and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, STAnn, 'STAnn', 2)  #111 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_30[0]  #111 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_30[1]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_3 = True  #111 (line in Coconut source)
            if _coconut_match_check_3:  #111 (line in Coconut source)
                text = _coconut_match_set_name_text  #111 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #111 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #111 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #111 (line in Coconut source)

                return _coconut_tail_call_of(inside)(  #111 (line in Coconut source)
                    ann, renderSimplyDecorated(text, inside, tree))  #112 (line in Coconut source)

        if not _coconut_match_check_3:  #114 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs) and ("inside" not in _coconut_match_kwargs):  #114 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_args[1]  #114 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, STConcat):  #114 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is STConcat and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, STConcat, 'STConcat', 1)  #114 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_32[0]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_3 = True  #114 (line in Coconut source)
            if _coconut_match_check_3:  #114 (line in Coconut source)
                text = _coconut_match_set_name_text  #114 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #114 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #114 (line in Coconut source)

                return _coconut_tail_call_of(mconcat)(  #114 (line in Coconut source)
                    [renderSimplyDecorated(text, inside, tree) for tree in trees])  #115 (line in Coconut source)



        if _coconut_match_check_3 is False:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def renderSimplyDecorated:', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)




if TYPE_CHECKING:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def renderSimplyDecoratedA(text: _coconut.typing.Callable[[str], T.Any], inside: _coconut.typing.Callable[[T.Any, T.Any], T.Any], tree: SimpleDocTree) -> T.Any:  #119 (line in Coconut source)
        """
    renderSimplyDecoratedA :: (Applicative f, Monoid out) => (Text -> f out) -> (ann -> f out -> f out) -> SimpleDocTree ann -> f out
    -- renderSimplyDecorated with effects
    """  #119 (line in Coconut source)

        if _coconut.isinstance(tree, STAnn):  #129 (line in Coconut source)
            ann = tree.ann  #129 (line in Coconut source)
            _coconut_case_tree_2 = tree.tree  #129 (line in Coconut source)
            return inside(  #129 (line in Coconut source)
                ann, renderSimplyDecoratedA(text, inside, _coconut_case_tree_2))  #130 (line in Coconut source)
        if _coconut.isinstance(tree, STConcat):  #132 (line in Coconut source)
            trees = tree.trees  #132 (line in Coconut source)
            return (  #133 (line in Coconut source)
                (fmap)(mconcat,  #135 (line in Coconut source)
                sequenceA([renderSimplyDecoratedA(text, inside, tree) for tree in trees])))  #134 (line in Coconut source)
        return renderSimplyDecorated(text, inside, tree)  #137 (line in Coconut source)


else:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    @_coconut_match_params('0 text, inside, tree', {"text": '_coconut.typing.Callable[[str], T.Any]', "inside": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "tree": 'SimpleDocTree', "return": 'T.Any'})  #123 (line in Coconut source)
    def renderSimplyDecoratedA(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """
    renderSimplyDecoratedA :: (Applicative f, Monoid out) => (Text -> f out) -> (ann -> f out -> f out) -> SimpleDocTree ann -> f out
    -- renderSimplyDecorated with effects
    """  #119 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        if not _coconut_match_check_4:  #129 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs) and ("inside" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_args[1]  #129 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, STAnn):  #129 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is STAnn and _coconut.len(_coconut_match_temp_33) == 2 else _coconut_match_data_fields(_coconut_match_temp_33, STAnn, 'STAnn', 2)  #129 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_34[0]  #129 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_34[1]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_4 = True  #129 (line in Coconut source)
            if _coconut_match_check_4:  #129 (line in Coconut source)
                text = _coconut_match_set_name_text  #129 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #129 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #129 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #129 (line in Coconut source)

                return _coconut_tail_call_of(inside)(  #129 (line in Coconut source)
                    ann, renderSimplyDecoratedA(text, inside, tree))  #130 (line in Coconut source)

        if not _coconut_match_check_4:  #132 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs) and ("inside" not in _coconut_match_kwargs):  #132 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #132 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_args[1]  #132 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, STConcat):  #132 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is STConcat and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, STConcat, 'STConcat', 1)  #132 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #132 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_36[0]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_4 = True  #132 (line in Coconut source)
            if _coconut_match_check_4:  #132 (line in Coconut source)
                text = _coconut_match_set_name_text  #132 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #132 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #132 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(mconcat,  #135 (line in Coconut source)
                    sequenceA([renderSimplyDecoratedA(text, inside, tree) for tree in trees]))  #134 (line in Coconut source)

        if not _coconut_match_check_4:  #137 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("inside" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tree" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #137 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("inside")  #137 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tree")  #137 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_37  #137 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_temp_38  #137 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_39  #137 (line in Coconut source)
                if not _coconut_match_kwargs:  #137 (line in Coconut source)
                    _coconut_match_check_4 = True  #137 (line in Coconut source)
            if _coconut_match_check_4:  #137 (line in Coconut source)
                text = _coconut_match_set_name_text  #137 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #137 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #137 (line in Coconut source)

                return _coconut_tail_call_of(renderSimplyDecorated)(text, inside, tree)  #137 (line in Coconut source)



        if _coconut_match_check_4 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def renderSimplyDecoratedA:', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




__all__ = [  #140 (line in Coconut source)
    "SimpleDocTree",  #141 (line in Coconut source)
    "STEmpty",  #142 (line in Coconut source)
    "STText",  #143 (line in Coconut source)
    "STLine",  #144 (line in Coconut source)
    "STAnn",  #145 (line in Coconut source)
    "STConcat",  #146 (line in Coconut source)
    "treeForm",  #147 (line in Coconut source)
    "alterAnnotationsST",  #148 (line in Coconut source)
    "reAnnotateST",  #149 (line in Coconut source)
    "unAnnotateST",  #150 (line in Coconut source)
    "renderSimplyDecorated",  #151 (line in Coconut source)
    "renderSimplyDecoratedA"]  #152 (line in Coconut source)
