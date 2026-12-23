#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe97a0929

# Compiled with Coconut version 3.4.0-post_dev34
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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


class _coconut_union_SimpleDocTree(_coconut.union_base):  #14 (line in Coconut source)
    """
    data SimpleDocTree ann
        = STEmpty | STText Text | STLine Int | STAnn ann (SimpleDocTree ann) | STConcat [SimpleDocTree ann]
    """  #18 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[STEmpty], _coconut.typing.Type[STText], _coconut.typing.Type[STLine], _coconut.typing.Type[STAnn], _coconut.typing.Type[STConcat]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SimpleDocTree]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('STEmpty', 'STText', 'STLine', 'STAnn', 'STConcat')  #14 (line in Coconut source)

    @_coconut_tco  #26 (line in Coconut source)
    def __fmap__(self: SimpleDocTree, func: _coconut.typing.Callable[[T.Any], T.Any]) -> SimpleDocTree:  # pyright: ignore[reportGeneralTypeIssues]  #26 (line in Coconut source)
        return _coconut_tail_call_of(reAnnotateST)(func, self)  #26 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #14 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SimpleDocTree'))(_coconut_union_SimpleDocTree)  #14 (line in Coconut source)
class STEmpty(_coconut_union_SimpleDocTree, _coconut.collections.namedtuple("STEmpty", ()), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ()  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

class STText(_coconut_union_SimpleDocTree, _coconut.typing.NamedTuple("STText", [("text", 'str')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('text',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        text: str  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #20 (line in Coconut source)
class STLine(_coconut_union_SimpleDocTree, _coconut.typing.NamedTuple("STLine", [("indent", 'int')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('indent',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        indent: int  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indent',))  #21 (line in Coconut source)
class STAnn(_coconut_union_SimpleDocTree, _coconut.typing.NamedTuple("STAnn", [("ann", 'T.Any'), ("tree", 'SimpleDocTree')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('ann', 'tree')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        ann: T.Any  #22 (line in Coconut source)
        tree: SimpleDocTree  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann, tree,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ann', 'tree'))  #22 (line in Coconut source)
class STConcat(_coconut_union_SimpleDocTree, _coconut.typing.NamedTuple("STConcat", [("trees", 'T.Tuple[SimpleDocTree, ...]')]), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('trees',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        trees: T.Tuple[SimpleDocTree, ...]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (trees,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('trees',))  #23 (line in Coconut source)

if TYPE_CHECKING:  #14 (line in Coconut source)
    SimpleDocTree = STEmpty | STText | STLine | STAnn | STConcat  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_SimpleDocTree.__union_variants__ = (STEmpty, STText, STLine, STAnn, STConcat)  #14 (line in Coconut source)
    _coconut_union_SimpleDocTree.__union__ = _coconut_union_SimpleDocTree  #14 (line in Coconut source)
    SimpleDocTree = _coconut_union_SimpleDocTree  #14 (line in Coconut source)

def _concat(trees: T.Any) -> SimpleDocTree:  #29 (line in Coconut source)
    """The trees in a reversed cons list, in order."""  #30 (line in Coconut source)
    _coconut_where_in_order_0 = ((tuple)((map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, (iterate)(_coconut.operator.itemgetter((1)), trees)))))[::-1]  #32 (line in Coconut source)


    return STEmpty() if not _coconut_where_in_order_0 else _coconut_where_in_order_0[0] if len(_coconut_where_in_order_0) == 1 else STConcat(_coconut_where_in_order_0)  #31 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_concat)  #29 (line in Coconut source)


if TYPE_CHECKING:  #35 (line in Coconut source)
    def _grow(opened: T.Any, elem: SimpleDoc) -> T.Any:  #35 (line in Coconut source)
        """Adds elem to the tree: opened is a cons list of the (annotation, trees) being filled in, innermost first."""  #35 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    @_coconut_match_params('2 opened, elem', {"opened": 'T.Any', "elem": 'SimpleDoc', "return": 'T.Any'})  #35 (line in Coconut source)
    def _grow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)
        """Adds elem to the tree: opened is a cons list of the (annotation, trees) being filled in, innermost first."""  #35 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #35 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)

        if TYPE_CHECKING:  #35 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #35 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_match_set_name_ann = _coconut_sentinel  #38 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #38 (line in Coconut source)
                _coconut_match_set_name_outer = _coconut_sentinel  #38 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #38 (line in Coconut source)
                ann = _coconut_sentinel  #38 (line in Coconut source)
                trees = _coconut_sentinel  #38 (line in Coconut source)
                outer = _coconut_sentinel  #38 (line in Coconut source)
                text = _coconut_sentinel  #38 (line in Coconut source)
            if _coconut_match_args_len == 2:  #38 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #38 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #38 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut.isinstance(_coconut_match_temp_1, SText)):  #38 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0[0]  #38 (line in Coconut source)
                    _coconut_match_set_name_outer = _coconut_match_temp_0[1]  #38 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, SText, 'SText', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2) and (_coconut_match_temp_3 is not None):  #38 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_2[0]  #38 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_2[1]  #38 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_3[0]  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #38 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #38 (line in Coconut source)
                outer = _coconut_match_set_name_outer  #38 (line in Coconut source)
                text = _coconut_match_set_name_text  #38 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #38 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _grow:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #38 (line in Coconut source)

                return ((ann, (STText(text), trees)), outer)  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            if not TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 2 else -1  #39 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #39 (line in Coconut source)
                if TYPE_CHECKING:  #39 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #39 (line in Coconut source)
                    _coconut_match_set_name_ann = _coconut_sentinel  #39 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_sentinel  #39 (line in Coconut source)
                    _coconut_match_set_name_outer = _coconut_sentinel  #39 (line in Coconut source)
                    _coconut_match_set_name_indent = _coconut_sentinel  #39 (line in Coconut source)
                    ann = _coconut_sentinel  #39 (line in Coconut source)
                    trees = _coconut_sentinel  #39 (line in Coconut source)
                    outer = _coconut_sentinel  #39 (line in Coconut source)
                    indent = _coconut_sentinel  #39 (line in Coconut source)
                if _coconut_match_args_len == 2:  #39 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #39 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #39 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2) and (_coconut.isinstance(_coconut_match_temp_5, SLine)):  #39 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4[0]  #39 (line in Coconut source)
                        _coconut_match_set_name_outer = _coconut_match_temp_4[1]  #39 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, SLine, 'SLine', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2) and (_coconut_match_temp_7 is not None):  #39 (line in Coconut source)
                            _coconut_match_set_name_ann = _coconut_match_temp_6[0]  #39 (line in Coconut source)
                            _coconut_match_set_name_trees = _coconut_match_temp_6[1]  #39 (line in Coconut source)
                            _coconut_match_set_name_indent = _coconut_match_temp_7[0]  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    ann = _coconut_match_set_name_ann  #39 (line in Coconut source)
                    trees = _coconut_match_set_name_trees  #39 (line in Coconut source)
                    outer = _coconut_match_set_name_outer  #39 (line in Coconut source)
                    indent = _coconut_match_set_name_indent  #39 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #39 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _grow:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #39 (line in Coconut source)

                    return ((ann, (STLine(indent), trees)), outer)  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            if TYPE_CHECKING:  #40 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                _coconut_match_set_name_opened = _coconut_sentinel  #40 (line in Coconut source)
                _coconut_match_set_name_ann = _coconut_sentinel  #40 (line in Coconut source)
                opened = _coconut_sentinel  #40 (line in Coconut source)
                ann = _coconut_sentinel  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("opened" not in _coconut_match_kwargs):  #40 (line in Coconut source)
                _coconut_match_set_name_opened = _coconut_match_args[0]  #40 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, SAnnPush):  #40 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, SAnnPush, 'SAnnPush', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #40 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_9[0]  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                opened = _coconut_match_set_name_opened  #40 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #40 (line in Coconut source)

                return ((ann, ()), opened)  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #41 (line in Coconut source)
                if TYPE_CHECKING:  #41 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #41 (line in Coconut source)
                    _coconut_match_set_name_ann = _coconut_sentinel  #41 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_sentinel  #41 (line in Coconut source)
                    _coconut_match_set_name_outer_ann = _coconut_sentinel  #41 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_sentinel  #41 (line in Coconut source)
                    _coconut_match_set_name_outer = _coconut_sentinel  #41 (line in Coconut source)
                    ann = _coconut_sentinel  #41 (line in Coconut source)
                    inside = _coconut_sentinel  #41 (line in Coconut source)
                    outer_ann = _coconut_sentinel  #41 (line in Coconut source)
                    trees = _coconut_sentinel  #41 (line in Coconut source)
                    outer = _coconut_sentinel  #41 (line in Coconut source)
                if _coconut_match_args_len == 2:  #41 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #41 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #41 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2) and (_coconut.isinstance(_coconut_match_temp_11, SAnnPop)):  #41 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10[0]  #41 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_10[1]  #41 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_11, SAnnPop, 'SAnnPop', 0)  # type: _coconut_matched_fields  #41 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2) and ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2) and (_coconut_match_temp_14 is not None):  #41 (line in Coconut source)
                            _coconut_match_set_name_ann = _coconut_match_temp_12[0]  #41 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_12[1]  #41 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_13[0]  #41 (line in Coconut source)
                            _coconut_match_set_name_outer = _coconut_match_temp_13[1]  #41 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #41 (line in Coconut source)
                                _coconut_match_set_name_outer_ann = _coconut_match_temp_15[0]  #41 (line in Coconut source)
                                _coconut_match_set_name_trees = _coconut_match_temp_15[1]  #41 (line in Coconut source)
                                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                    _coconut_match_check_0 = True  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    ann = _coconut_match_set_name_ann  #41 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #41 (line in Coconut source)
                    outer_ann = _coconut_match_set_name_outer_ann  #41 (line in Coconut source)
                    trees = _coconut_match_set_name_trees  #41 (line in Coconut source)
                    outer = _coconut_match_set_name_outer  #41 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #41 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _grow:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #41 (line in Coconut source)

                    return ((outer_ann, (STAnn(ann, _concat(inside)), trees)), outer)  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #43 (line in Coconut source)
            if _coconut_match_args_len == 2:  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)

                raise ValueError("treeForm: an annotation ended that hadn't started")  #44 (line in Coconut source)



        if _coconut_match_check_0 is False:  #35 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _grow:', _coconut_match_args, _coconut_match_kwargs)  #35 (line in Coconut source)




@_coconut_tco  #47 (line in Coconut source)
def treeForm(stream: SimpleDocStream) -> SimpleDocTree:  #47 (line in Coconut source)
    """
    treeForm :: SimpleDocStream ann -> SimpleDocTree ann
    """  #50 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #51 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
        _coconut_match_check_1 = False  #51 (line in Coconut source)
        if TYPE_CHECKING:  #51 (line in Coconut source)
            _coconut_match_set_name_trees = _coconut_sentinel  #51 (line in Coconut source)
            trees = _coconut_sentinel  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        if _coconut_match_args_len == 1:  #51 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[0]  #51 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #51 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_temp_16[0]  #51 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #51 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_match_temp_17[1]  #51 (line in Coconut source)
                    if not _coconut_match_kwargs:  #51 (line in Coconut source)
                        _coconut_match_check_1 = True  #51 (line in Coconut source)
        if _coconut_match_check_1:  #51 (line in Coconut source)
            trees = _coconut_match_set_name_trees  #51 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #51 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'reduce(_grow, stream, ((None, ()), ())) |> (def (((_, trees), _)) => _concat(trees))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)
        if _coconut_match_check_1 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('reduce(_grow, stream, ((None, ()), ())) |> (def (((_, trees), _)) => _concat(trees))', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)
        return _coconut_tail_call_of(_concat)(trees)  #51 (line in Coconut source)

    return _coconut_tail_call_of(((_coconut_lambda_0)))(reduce(_grow, stream, ((None, ()), ())))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(treeForm)  #47 (line in Coconut source)


if TYPE_CHECKING:  #54 (line in Coconut source)
    def alterAnnotationsST(func: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]], tree: SimpleDocTree) -> SimpleDocTree:  #54 (line in Coconut source)
        """
    alterAnnotationsST :: (ann -> [ann']) -> SimpleDocTree ann -> SimpleDocTree ann'
    """  #54 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    @_coconut_match_params('0 func, tree', {"func": '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]]', "tree": 'SimpleDocTree', "return": 'SimpleDocTree'})  #54 (line in Coconut source)
    def alterAnnotationsST(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
        """
    alterAnnotationsST :: (ann -> [ann']) -> SimpleDocTree ann -> SimpleDocTree ann'
    """  #54 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        if TYPE_CHECKING:  #54 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #54 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        if not _coconut_match_check_2:  #59 (line in Coconut source)
            if TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #59 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #59 (line in Coconut source)
                func = _coconut_sentinel  #59 (line in Coconut source)
                trees = _coconut_sentinel  #59 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #59 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #59 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, STConcat):  #59 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is STConcat and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, STConcat, 'STConcat', 1)  #59 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #59 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_19[0]  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_2 = True  #59 (line in Coconut source)
            if _coconut_match_check_2:  #59 (line in Coconut source)
                func = _coconut_match_set_name_func  #59 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #59 (line in Coconut source)

                return STConcat(tuple((alterAnnotationsST(func, tree) for tree in trees)))  #59 (line in Coconut source)

        if not _coconut_match_check_2:  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #60 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #60 (line in Coconut source)
                _coconut_match_set_name_ann = _coconut_sentinel  #60 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #60 (line in Coconut source)
                func = _coconut_sentinel  #60 (line in Coconut source)
                ann = _coconut_sentinel  #60 (line in Coconut source)
                tree = _coconut_sentinel  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #60 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #60 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, STAnn):  #60 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is STAnn and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, STAnn, 'STAnn', 2)  #60 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_21[0]  #60 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_21[1]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_2 = True  #60 (line in Coconut source)
            if _coconut_match_check_2:  #60 (line in Coconut source)
                func = _coconut_match_set_name_func  #60 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #60 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #60 (line in Coconut source)

                return reduce(lambda inside, new: STAnn(new, inside), reversed(func(ann)), alterAnnotationsST(func, tree))  #61 (line in Coconut source)

        if not _coconut_match_check_2:  #62 (line in Coconut source)
            if TYPE_CHECKING:  #62 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #62 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #62 (line in Coconut source)
                tree = _coconut_sentinel  #62 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tree" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tree")  #62 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_22  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_2 = True  #62 (line in Coconut source)
            if _coconut_match_check_2:  #62 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #62 (line in Coconut source)

                return tree  #62 (line in Coconut source)



        if _coconut_match_check_2 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def alterAnnotationsST:', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




@_coconut_tco  #65 (line in Coconut source)
def reAnnotateST(func: _coconut.typing.Callable[[T.Any], T.Any], tree: SimpleDocTree) -> SimpleDocTree:  #65 (line in Coconut source)
    """
    reAnnotateST :: (ann -> ann') -> SimpleDocTree ann -> SimpleDocTree ann'
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotationsST)(lambda ann: (func(ann),), tree)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reAnnotateST)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def unAnnotateST(tree: SimpleDocTree) -> SimpleDocTree:  #72 (line in Coconut source)
    """
    unAnnotateST :: SimpleDocTree ann -> SimpleDocTree xxx
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(alterAnnotationsST)(const(()), tree)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unAnnotateST)  #72 (line in Coconut source)


if TYPE_CHECKING:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def renderSimplyDecorated(text: _coconut.typing.Callable[[str], T.Any], inside: _coconut.typing.Callable[[T.Any, T.Any], T.Any], tree: SimpleDocTree) -> T.Any:  #79 (line in Coconut source)
        """
    renderSimplyDecorated :: Monoid out => (Text -> out) -> (ann -> out -> out) -> SimpleDocTree ann -> out
    -- with inside(ann, out) for what's annotated:
    --  renderSimplyDecorated(ident, (tag, x) => f"<{tag}>{x}</{tag}>", tree)
    """  #79 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #79 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(text: _coconut.typing.Callable[[str], T.Any], inside: _coconut.typing.Callable[[T.Any, T.Any], T.Any], tree: SimpleDocTree) -> None:  #79 (line in Coconut source)
        if _coconut.isinstance(tree, STEmpty) or _coconut.isinstance(tree, STText) or _coconut.isinstance(tree, STLine) or _coconut.isinstance(tree, STAnn) or _coconut.isinstance(tree, STConcat):  #79 (line in Coconut source)
            pass  #79 (line in Coconut source)
        else:  #79 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #79 (line in Coconut source)

else:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    @_coconut_match_params('3 text, inside, tree', {"text": '_coconut.typing.Callable[[str], T.Any]', "inside": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "tree": 'SimpleDocTree', "return": 'T.Any'})  #84 (line in Coconut source)
    def renderSimplyDecorated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
        """
    renderSimplyDecorated :: Monoid out => (Text -> out) -> (ann -> out -> out) -> SimpleDocTree ann -> out
    -- with inside(ann, out) for what's annotated:
    --  renderSimplyDecorated(ident, (tag, x) => f"<{tag}>{x}</{tag}>", tree)
    """  #79 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #79 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        if not _coconut_match_check_3:  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #86 (line in Coconut source)
                text = _coconut_sentinel  #86 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs):  #86 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, STEmpty):  #86 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is STEmpty and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, STEmpty, 'STEmpty', 0)  #86 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_3 = True  #86 (line in Coconut source)
            if _coconut_match_check_3:  #86 (line in Coconut source)
                text = _coconut_match_set_name_text  #86 (line in Coconut source)

                return _coconut_tail_call_of(text)("")  #86 (line in Coconut source)

        if not _coconut_match_check_3:  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #87 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #87 (line in Coconut source)
                _coconut_match_set_name_string = _coconut_sentinel  #87 (line in Coconut source)
                text = _coconut_sentinel  #87 (line in Coconut source)
                string = _coconut_sentinel  #87 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, STText):  #87 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is STText and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, STText, 'STText', 1)  #87 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_string = _coconut_match_temp_26[0]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_3 = True  #87 (line in Coconut source)
            if _coconut_match_check_3:  #87 (line in Coconut source)
                text = _coconut_match_set_name_text  #87 (line in Coconut source)
                string = _coconut_match_set_name_string  #87 (line in Coconut source)

                return _coconut_tail_call_of(text)(string)  #87 (line in Coconut source)

        if not _coconut_match_check_3:  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #88 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #88 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_sentinel  #88 (line in Coconut source)
                text = _coconut_sentinel  #88 (line in Coconut source)
                indent = _coconut_sentinel  #88 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, STLine):  #88 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is STLine and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, STLine, 'STLine', 1)  #88 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_indent = _coconut_match_temp_28[0]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_3 = True  #88 (line in Coconut source)
            if _coconut_match_check_3:  #88 (line in Coconut source)
                text = _coconut_match_set_name_text  #88 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #88 (line in Coconut source)

                return _coconut_tail_call_of(text)("\n" + " " * indent)  #88 (line in Coconut source)

        if not _coconut_match_check_3:  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #89 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #89 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_sentinel  #89 (line in Coconut source)
                _coconut_match_set_name_ann = _coconut_sentinel  #89 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #89 (line in Coconut source)
                text = _coconut_sentinel  #89 (line in Coconut source)
                inside = _coconut_sentinel  #89 (line in Coconut source)
                ann = _coconut_sentinel  #89 (line in Coconut source)
                tree = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs) and ("inside" not in _coconut_match_kwargs):  #89 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #89 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_args[1]  #89 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, STAnn):  #89 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is STAnn and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, STAnn, 'STAnn', 2)  #89 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_30[0]  #89 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_30[1]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_3 = True  #89 (line in Coconut source)
            if _coconut_match_check_3:  #89 (line in Coconut source)
                text = _coconut_match_set_name_text  #89 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #89 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #89 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #89 (line in Coconut source)

                return _coconut_tail_call_of(inside)(ann, renderSimplyDecorated(text, inside, tree))  #89 (line in Coconut source)

        if not _coconut_match_check_3:  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #90 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_sentinel  #90 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #90 (line in Coconut source)
                text = _coconut_sentinel  #90 (line in Coconut source)
                inside = _coconut_sentinel  #90 (line in Coconut source)
                trees = _coconut_sentinel  #90 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs) and ("inside" not in _coconut_match_kwargs):  #90 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #90 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_args[1]  #90 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, STConcat):  #90 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is STConcat and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, STConcat, 'STConcat', 1)  #90 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_32[0]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_3 = True  #90 (line in Coconut source)
            if _coconut_match_check_3:  #90 (line in Coconut source)
                text = _coconut_match_set_name_text  #90 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #90 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #90 (line in Coconut source)

                return _coconut_tail_call_of(mconcat)([renderSimplyDecorated(text, inside, tree) for tree in trees])  #90 (line in Coconut source)



        if _coconut_match_check_3 is False:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def renderSimplyDecorated:', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)




if TYPE_CHECKING:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def renderSimplyDecoratedA(text: _coconut.typing.Callable[[str], T.Any], inside: _coconut.typing.Callable[[T.Any, T.Any], T.Any], tree: SimpleDocTree) -> T.Any:  #93 (line in Coconut source)
        """
    renderSimplyDecoratedA :: (Applicative f, Monoid out) => (Text -> f out) -> (ann -> f out -> f out) -> SimpleDocTree ann -> f out
    -- renderSimplyDecorated with effects
    """  #93 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    @_coconut_match_params('0 text, inside, tree', {"text": '_coconut.typing.Callable[[str], T.Any]', "inside": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "tree": 'SimpleDocTree', "return": 'T.Any'})  #97 (line in Coconut source)
    def renderSimplyDecoratedA(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """
    renderSimplyDecoratedA :: (Applicative f, Monoid out) => (Text -> f out) -> (ann -> f out -> f out) -> SimpleDocTree ann -> f out
    -- renderSimplyDecorated with effects
    """  #93 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        if TYPE_CHECKING:  #93 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #93 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        if not _coconut_match_check_4:  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #99 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_sentinel  #99 (line in Coconut source)
                _coconut_match_set_name_ann = _coconut_sentinel  #99 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #99 (line in Coconut source)
                text = _coconut_sentinel  #99 (line in Coconut source)
                inside = _coconut_sentinel  #99 (line in Coconut source)
                ann = _coconut_sentinel  #99 (line in Coconut source)
                tree = _coconut_sentinel  #99 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs) and ("inside" not in _coconut_match_kwargs):  #99 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #99 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_args[1]  #99 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, STAnn):  #99 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is STAnn and _coconut.len(_coconut_match_temp_33) == 2 else _coconut_match_data_fields(_coconut_match_temp_33, STAnn, 'STAnn', 2)  #99 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #99 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_34[0]  #99 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_34[1]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_4 = True  #99 (line in Coconut source)
            if _coconut_match_check_4:  #99 (line in Coconut source)
                text = _coconut_match_set_name_text  #99 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #99 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #99 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #99 (line in Coconut source)

                return _coconut_tail_call_of(inside)(ann, renderSimplyDecoratedA(text, inside, tree))  #99 (line in Coconut source)

        if not _coconut_match_check_4:  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #100 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #100 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_sentinel  #100 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #100 (line in Coconut source)
                text = _coconut_sentinel  #100 (line in Coconut source)
                inside = _coconut_sentinel  #100 (line in Coconut source)
                trees = _coconut_sentinel  #100 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("text" not in _coconut_match_kwargs) and ("inside" not in _coconut_match_kwargs):  #100 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_args[1]  #100 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, STConcat):  #100 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is STConcat and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, STConcat, 'STConcat', 1)  #100 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_36[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_4 = True  #100 (line in Coconut source)
            if _coconut_match_check_4:  #100 (line in Coconut source)
                text = _coconut_match_set_name_text  #100 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #100 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #100 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(mconcat, sequenceA([renderSimplyDecoratedA(text, inside, tree) for tree in trees]))  #101 (line in Coconut source)

        if not _coconut_match_check_4:  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #102 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #102 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_sentinel  #102 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #102 (line in Coconut source)
                text = _coconut_sentinel  #102 (line in Coconut source)
                inside = _coconut_sentinel  #102 (line in Coconut source)
                tree = _coconut_sentinel  #102 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("inside" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tree" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #102 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("inside")  #102 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tree")  #102 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_37  #102 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_temp_38  #102 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_39  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_4 = True  #102 (line in Coconut source)
            if _coconut_match_check_4:  #102 (line in Coconut source)
                text = _coconut_match_set_name_text  #102 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #102 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #102 (line in Coconut source)

                return _coconut_tail_call_of(renderSimplyDecorated)(text, inside, tree)  #102 (line in Coconut source)



        if _coconut_match_check_4 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def renderSimplyDecoratedA:', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




__all__ = [  #105 (line in Coconut source)
    "SimpleDocTree",  #106 (line in Coconut source)
    "STEmpty",  #107 (line in Coconut source)
    "STText",  #108 (line in Coconut source)
    "STLine",  #109 (line in Coconut source)
    "STAnn",  #110 (line in Coconut source)
    "STConcat",  #111 (line in Coconut source)
    "treeForm",  #112 (line in Coconut source)
    "alterAnnotationsST",  #113 (line in Coconut source)
    "reAnnotateST",  #114 (line in Coconut source)
    "unAnnotateST",  #115 (line in Coconut source)
    "renderSimplyDecorated",  #116 (line in Coconut source)
    "renderSimplyDecoratedA"]  #117 (line in Coconut source)
