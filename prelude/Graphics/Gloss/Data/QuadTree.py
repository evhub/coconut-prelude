#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xafd140a5

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Graphics/Gloss/Data/QuadTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Gloss.Data.QuadTree (the gloss-algorithms package): a square of values,
most of which aren't there, as quarters of quarters, down to squares whose size
is 1.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Extent import Coord  #10 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Extent import cutQuadOfExtent  #10 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Extent import Extent  #10 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Extent import pathToCoord  #10 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Quad import allQuads  #16 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Quad import NE  #16 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Quad import NW  #16 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Quad import Quad  #16 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Quad import SE  #16 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Quad import SW  #16 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #19 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_type_first_QuadTree(_coconut.type_first['QuadTree']): pass  # pyright: ignore[reportMissingTypeArgument]  #19 (line in Coconut source)
class _coconut_union_QuadTree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #19 (line in Coconut source)
    """
    data QuadTree a = TNil | TLeaf a | TNode (QuadTree a) (QuadTree a) (QuadTree a) (QuadTree a)
    """  #22 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    if TYPE_CHECKING:  #19 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_QuadTree[_coconut.typing.Any]], ...]]'  #19 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_QuadTree[_coconut.typing.Any]]]'  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        _coconut_union_variants = ('TNil', 'TLeaf', 'TNode')  #19 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_QuadTree = _coconut.class_named(_coconut_py_str('QuadTree'))(_coconut_union_QuadTree)  #19 (line in Coconut source)
class TNil(_coconut_union_QuadTree[_coconut_typevar_A_0], _coconut.collections.namedtuple("TNil", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_tuple_TLeaf(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        pass  #24 (line in Coconut source)
    class _coconut_data_fields_TLeaf(_coconut_type_first_QuadTree, _coconut_data_tuple_TLeaf[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __match_args__ = ('value',)  #24 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_TLeaf(_coconut.NamedTuple("TLeaf", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class TLeaf(_coconut_union_QuadTree[_coconut_typevar_A_0], _coconut_data_fields_TLeaf[_coconut_typevar_A_0], _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('value',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        value: _coconut_typevar_A_0  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #24 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_tuple_TNode(_coconut.typing.Tuple[_coconut.typing.Union['QuadTree[_coconut_typevar_A_0]', '_coconut_never_type_QuadTree'], 'QuadTree[_coconut_typevar_A_0]', 'QuadTree[_coconut_typevar_A_0]', 'QuadTree[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        pass  #25 (line in Coconut source)
    class _coconut_data_fields_TNode(_coconut_type_first_QuadTree, _coconut_data_tuple_TNode[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __match_args__ = ('nw', 'ne', 'sw', 'se')  #25 (line in Coconut source)
        def __new__(cls, nw: 'QuadTree[_coconut_typevar_A_0]', ne: 'QuadTree[_coconut_typevar_A_0]', sw: 'QuadTree[_coconut_typevar_A_0]', se: 'QuadTree[_coconut_typevar_A_0]'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def nw(self) -> 'QuadTree[_coconut_typevar_A_0]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def ne(self) -> 'QuadTree[_coconut_typevar_A_0]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def sw(self) -> 'QuadTree[_coconut_typevar_A_0]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def se(self) -> 'QuadTree[_coconut_typevar_A_0]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_TNode(_coconut.NamedTuple("TNode", [("nw", 'QuadTree[_coconut_typevar_A_0]'), ("ne", 'QuadTree[_coconut_typevar_A_0]'), ("sw", 'QuadTree[_coconut_typevar_A_0]'), ("se", 'QuadTree[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class TNode(_coconut_union_QuadTree[_coconut_typevar_A_0], _coconut_data_fields_TNode[_coconut_typevar_A_0], _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('nw', 'ne', 'sw', 'se')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        nw: QuadTree[_coconut_typevar_A_0]  #25 (line in Coconut source)
        ne: QuadTree[_coconut_typevar_A_0]  #25 (line in Coconut source)
        sw: QuadTree[_coconut_typevar_A_0]  #25 (line in Coconut source)
        se: QuadTree[_coconut_typevar_A_0]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nw, ne, sw, se,) = _coconut.data_field_getters(4)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nw', 'ne', 'sw', 'se'))  #25 (line in Coconut source)


#: emptyTree :: QuadTree a
if TYPE_CHECKING:  #19 (line in Coconut source)
    _coconut_never_type_QuadTree: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_TLeaf[_coconut.typing.Any], _coconut_data_tuple_TNode[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #19 (line in Coconut source)
    QuadTree: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_QuadTree, TNil[_coconut_typevar_A_0], TLeaf[_coconut_typevar_A_0], TNode[_coconut_typevar_A_0]]  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_union_QuadTree.__union_variants__ = (TNil, TLeaf, TNode)  #19 (line in Coconut source)
    _coconut_union_QuadTree.__union__ = _coconut_union_QuadTree  #19 (line in Coconut source)
    QuadTree = _coconut_union_QuadTree  #19 (line in Coconut source)

emptyTree: QuadTree[T.Any] = TNil()  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)

#: emptyNode :: QuadTree a
emptyNode: QuadTree[T.Any] = TNode(TNil(), TNil(), TNil(), TNil())  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)


if TYPE_CHECKING:  #35 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    def takeQuadOfTree(quad: Quad, tree: QuadTree[_coconut_typevar_A_1]) -> Maybe[QuadTree[_coconut_typevar_A_1]]:  #35 (line in Coconut source)
        """
    takeQuadOfTree :: Quad -> QuadTree a -> Maybe (QuadTree a)
    """  #35 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, NW, 'NW', 0)  # type: _coconut_matched_fields  #40 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, NE, 'NE', 0)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, SW, 'SW', 0)  # type: _coconut_matched_fields  #42 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, SE, 'SE', 0)  # type: _coconut_matched_fields  #43 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NW, _coconut.typing.cast(NW, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #40 (line in Coconut source)
        if _coconut.is_instance(quad, _coconut_case_instance_0) and _coconut.isinstance(tree, TNode):  #40 (line in Coconut source)
            nw = tree.nw  #40 (line in Coconut source)
            return Just(nw)  #40 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(NE, _coconut.typing.cast(NE, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #41 (line in Coconut source)
        if _coconut.is_instance(quad, _coconut_case_instance_1) and _coconut.isinstance(tree, TNode):  #41 (line in Coconut source)
            ne = tree.ne  #41 (line in Coconut source)
            return Just(ne)  #41 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(SW, _coconut.typing.cast(SW, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #42 (line in Coconut source)
        if _coconut.is_instance(quad, _coconut_case_instance_2) and _coconut.isinstance(tree, TNode):  #42 (line in Coconut source)
            sw = tree.sw  #42 (line in Coconut source)
            return Just(sw)  #42 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(SE, _coconut.typing.cast(SE, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #43 (line in Coconut source)
        if _coconut.is_instance(quad, _coconut_case_instance_3) and _coconut.isinstance(tree, TNode):  #43 (line in Coconut source)
            se = tree.se  #43 (line in Coconut source)
            return Just(se)  #43 (line in Coconut source)
        return nothing  #44 (line in Coconut source)


else:  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    @_coconut_match_params('2 quad, tree', {"quad": 'Quad'})  #35 (line in Coconut source)
    def takeQuadOfTree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)
        """
    takeQuadOfTree :: Quad -> QuadTree a -> Maybe (QuadTree a)
    """  #35 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #35 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
        if not _coconut_match_check_0:  #40 (line in Coconut source)
            if _coconut_match_args_len == 2:  #40 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #40 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #40 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, NW if TYPE_CHECKING or _coconut_type(NW) is _coconut_type else _coconut_checkable(NW))) and (_coconut.isinstance(_coconut_match_temp_1, TNode)):  #40 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, NW, 'NW', 0)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is TNode and _coconut.len(_coconut_match_temp_1) == 4 else _coconut_match_data_fields(_coconut_match_temp_1, TNode, 'TNode', 4)  #40 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #40 (line in Coconut source)
                        _coconut_match_set_name_nw = _coconut_match_temp_3[0]  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #40 (line in Coconut source)
                        _coconut_match_check_0 = None  #40 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, NW, 'NW', 0, ())  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                nw = _coconut_match_set_name_nw  #40 (line in Coconut source)

                return _coconut_tail_call_of(Just)(nw)  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if _coconut_match_args_len == 2:  #41 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #41 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #41 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_4, NE if TYPE_CHECKING or _coconut_type(NE) is _coconut_type else _coconut_checkable(NE))) and (_coconut.isinstance(_coconut_match_temp_5, TNode)):  #41 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, NE, 'NE', 0)  # type: _coconut_matched_fields  #41 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is TNode and _coconut.len(_coconut_match_temp_5) == 4 else _coconut_match_data_fields(_coconut_match_temp_5, TNode, 'TNode', 4)  #41 (line in Coconut source)
                    if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #41 (line in Coconut source)
                        _coconut_match_set_name_ne = _coconut_match_temp_7[1]  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #41 (line in Coconut source)
                        _coconut_match_check_0 = None  #41 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, NE, 'NE', 0, ())  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                ne = _coconut_match_set_name_ne  #41 (line in Coconut source)

                return _coconut_tail_call_of(Just)(ne)  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            if _coconut_match_args_len == 2:  #42 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #42 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #42 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_8, SW if TYPE_CHECKING or _coconut_type(SW) is _coconut_type else _coconut_checkable(SW))) and (_coconut.isinstance(_coconut_match_temp_9, TNode)):  #42 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, SW, 'SW', 0)  # type: _coconut_matched_fields  #42 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is TNode and _coconut.len(_coconut_match_temp_9) == 4 else _coconut_match_data_fields(_coconut_match_temp_9, TNode, 'TNode', 4)  #42 (line in Coconut source)
                    if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #42 (line in Coconut source)
                        _coconut_match_set_name_sw = _coconut_match_temp_11[2]  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #42 (line in Coconut source)
                        _coconut_match_check_0 = None  #42 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, SW, 'SW', 0, ())  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                sw = _coconut_match_set_name_sw  #42 (line in Coconut source)

                return _coconut_tail_call_of(Just)(sw)  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if _coconut_match_args_len == 2:  #43 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #43 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #43 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_12, SE if TYPE_CHECKING or _coconut_type(SE) is _coconut_type else _coconut_checkable(SE))) and (_coconut.isinstance(_coconut_match_temp_13, TNode)):  #43 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, SE, 'SE', 0)  # type: _coconut_matched_fields  #43 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is TNode and _coconut.len(_coconut_match_temp_13) == 4 else _coconut_match_data_fields(_coconut_match_temp_13, TNode, 'TNode', 4)  #43 (line in Coconut source)
                    if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #43 (line in Coconut source)
                        _coconut_match_set_name_se = _coconut_match_temp_15[3]  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #43 (line in Coconut source)
                        _coconut_match_check_0 = None  #43 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, SE, 'SE', 0, ())  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                se = _coconut_match_set_name_se  #43 (line in Coconut source)

                return _coconut_tail_call_of(Just)(se)  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if _coconut_match_args_len == 2:  #44 (line in Coconut source)
                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                    _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)

                return nothing  #44 (line in Coconut source)



        if not _coconut_match_check_0:  #35 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def takeQuadOfTree[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #35 (line in Coconut source)




if TYPE_CHECKING:  #47 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #47 (line in Coconut source)
    def liftToQuad(quad: Quad, func: _coconut.typing.Callable[[QuadTree[_coconut_typevar_A_2]], QuadTree[_coconut_typevar_A_2]], tree: QuadTree[_coconut_typevar_A_2]) -> QuadTree[_coconut_typevar_A_2]:  #47 (line in Coconut source)
        """
    liftToQuad :: Quad -> (QuadTree a -> QuadTree a) -> QuadTree a -> QuadTree a
    -- changes one quarter, if there are any
    """  #47 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, NW, 'NW', 0)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, NE, 'NE', 0)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, SW, 'SW', 0)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, SE, 'SE', 0)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(NW, _coconut.typing.cast(NW, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #57 (line in Coconut source)
        if _coconut.is_instance(quad, _coconut_case_instance_4) and _coconut.isinstance(tree, TNode):  #57 (line in Coconut source)
            _coconut_case_nw_0 = tree.nw  #57 (line in Coconut source)
            _coconut_case_ne_0 = tree.ne  #57 (line in Coconut source)
            _coconut_case_sw_0 = tree.sw  #57 (line in Coconut source)
            _coconut_case_se_0 = tree.se  #57 (line in Coconut source)
            return TNode(func(_coconut_case_nw_0), _coconut_case_ne_0, _coconut_case_sw_0, _coconut_case_se_0)  #57 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(NE, _coconut.typing.cast(NE, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #58 (line in Coconut source)
        if _coconut.is_instance(quad, _coconut_case_instance_5) and _coconut.isinstance(tree, TNode):  #58 (line in Coconut source)
            _coconut_case_nw_1 = tree.nw  #58 (line in Coconut source)
            _coconut_case_ne_1 = tree.ne  #58 (line in Coconut source)
            _coconut_case_sw_1 = tree.sw  #58 (line in Coconut source)
            _coconut_case_se_1 = tree.se  #58 (line in Coconut source)
            return TNode(_coconut_case_nw_1, func(_coconut_case_ne_1), _coconut_case_sw_1, _coconut_case_se_1)  #58 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(SW, _coconut.typing.cast(SW, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #59 (line in Coconut source)
        if _coconut.is_instance(quad, _coconut_case_instance_6) and _coconut.isinstance(tree, TNode):  #59 (line in Coconut source)
            _coconut_case_nw_2 = tree.nw  #59 (line in Coconut source)
            _coconut_case_ne_2 = tree.ne  #59 (line in Coconut source)
            _coconut_case_sw_2 = tree.sw  #59 (line in Coconut source)
            _coconut_case_se_2 = tree.se  #59 (line in Coconut source)
            return TNode(_coconut_case_nw_2, _coconut_case_ne_2, func(_coconut_case_sw_2), _coconut_case_se_2)  #59 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(SE, _coconut.typing.cast(SE, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #60 (line in Coconut source)
        if _coconut.is_instance(quad, _coconut_case_instance_7) and _coconut.isinstance(tree, TNode):  #60 (line in Coconut source)
            _coconut_case_nw_3 = tree.nw  #60 (line in Coconut source)
            _coconut_case_ne_3 = tree.ne  #60 (line in Coconut source)
            _coconut_case_sw_3 = tree.sw  #60 (line in Coconut source)
            _coconut_case_se_3 = tree.se  #60 (line in Coconut source)
            return TNode(_coconut_case_nw_3, _coconut_case_ne_3, _coconut_case_sw_3, func(_coconut_case_se_3))  #60 (line in Coconut source)
        _coconut_case_tree_0 = _coconut_sentinel  #61 (line in Coconut source)
        return _coconut_case_tree_0  #61 (line in Coconut source)


else:  #47 (line in Coconut source)
    @_coconut_match_params('1 quad, func, tree', {"quad": 'Quad'})  #47 (line in Coconut source)
    def liftToQuad(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)
        """
    liftToQuad :: Quad -> (QuadTree a -> QuadTree a) -> QuadTree a -> QuadTree a
    -- changes one quarter, if there are any
    """  #47 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #47 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
        if not _coconut_match_check_1:  #57 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #57 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #57 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #57 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2]  #57 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_16, NW if TYPE_CHECKING or _coconut_type(NW) is _coconut_type else _coconut_checkable(NW))) and (_coconut.isinstance(_coconut_match_temp_17, TNode)):  #57 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, NW, 'NW', 0)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is TNode and _coconut.len(_coconut_match_temp_17) == 4 else _coconut_match_data_fields(_coconut_match_temp_17, TNode, 'TNode', 4)  #57 (line in Coconut source)
                    if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_19 is not None):  #57 (line in Coconut source)
                        _coconut_match_set_name_nw = _coconut_match_temp_19[0]  #57 (line in Coconut source)
                        _coconut_match_set_name_ne = _coconut_match_temp_19[1]  #57 (line in Coconut source)
                        _coconut_match_set_name_sw = _coconut_match_temp_19[2]  #57 (line in Coconut source)
                        _coconut_match_set_name_se = _coconut_match_temp_19[3]  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_1 = True  #57 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #57 (line in Coconut source)
                        _coconut_match_check_1 = None  #57 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_16, NW, 'NW', 0, ())  #57 (line in Coconut source)
            if _coconut_match_check_1:  #57 (line in Coconut source)
                func = _coconut_match_set_name_func  #57 (line in Coconut source)
                nw = _coconut_match_set_name_nw  #57 (line in Coconut source)
                ne = _coconut_match_set_name_ne  #57 (line in Coconut source)
                sw = _coconut_match_set_name_sw  #57 (line in Coconut source)
                se = _coconut_match_set_name_se  #57 (line in Coconut source)

                return TNode(func(nw), ne, sw, se)  #57 (line in Coconut source)

        if not _coconut_match_check_1:  #58 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #58 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #58 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #58 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #58 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_20, NE if TYPE_CHECKING or _coconut_type(NE) is _coconut_type else _coconut_checkable(NE))) and (_coconut.isinstance(_coconut_match_temp_21, TNode)):  #58 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, NE, 'NE', 0)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is TNode and _coconut.len(_coconut_match_temp_21) == 4 else _coconut_match_data_fields(_coconut_match_temp_21, TNode, 'TNode', 4)  #58 (line in Coconut source)
                    if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_23 is not None):  #58 (line in Coconut source)
                        _coconut_match_set_name_nw = _coconut_match_temp_23[0]  #58 (line in Coconut source)
                        _coconut_match_set_name_ne = _coconut_match_temp_23[1]  #58 (line in Coconut source)
                        _coconut_match_set_name_sw = _coconut_match_temp_23[2]  #58 (line in Coconut source)
                        _coconut_match_set_name_se = _coconut_match_temp_23[3]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_1 = True  #58 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #58 (line in Coconut source)
                        _coconut_match_check_1 = None  #58 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_20, NE, 'NE', 0, ())  #58 (line in Coconut source)
            if _coconut_match_check_1:  #58 (line in Coconut source)
                func = _coconut_match_set_name_func  #58 (line in Coconut source)
                nw = _coconut_match_set_name_nw  #58 (line in Coconut source)
                ne = _coconut_match_set_name_ne  #58 (line in Coconut source)
                sw = _coconut_match_set_name_sw  #58 (line in Coconut source)
                se = _coconut_match_set_name_se  #58 (line in Coconut source)

                return TNode(nw, func(ne), sw, se)  #58 (line in Coconut source)

        if not _coconut_match_check_1:  #59 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #59 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #59 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #59 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #59 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_24, SW if TYPE_CHECKING or _coconut_type(SW) is _coconut_type else _coconut_checkable(SW))) and (_coconut.isinstance(_coconut_match_temp_25, TNode)):  #59 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, SW, 'SW', 0)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is TNode and _coconut.len(_coconut_match_temp_25) == 4 else _coconut_match_data_fields(_coconut_match_temp_25, TNode, 'TNode', 4)  #59 (line in Coconut source)
                    if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #59 (line in Coconut source)
                        _coconut_match_set_name_nw = _coconut_match_temp_27[0]  #59 (line in Coconut source)
                        _coconut_match_set_name_ne = _coconut_match_temp_27[1]  #59 (line in Coconut source)
                        _coconut_match_set_name_sw = _coconut_match_temp_27[2]  #59 (line in Coconut source)
                        _coconut_match_set_name_se = _coconut_match_temp_27[3]  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_1 = True  #59 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #59 (line in Coconut source)
                        _coconut_match_check_1 = None  #59 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, SW, 'SW', 0, ())  #59 (line in Coconut source)
            if _coconut_match_check_1:  #59 (line in Coconut source)
                func = _coconut_match_set_name_func  #59 (line in Coconut source)
                nw = _coconut_match_set_name_nw  #59 (line in Coconut source)
                ne = _coconut_match_set_name_ne  #59 (line in Coconut source)
                sw = _coconut_match_set_name_sw  #59 (line in Coconut source)
                se = _coconut_match_set_name_se  #59 (line in Coconut source)

                return TNode(nw, ne, func(sw), se)  #59 (line in Coconut source)

        if not _coconut_match_check_1:  #60 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #60 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #60 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #60 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2]  #60 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_28, SE if TYPE_CHECKING or _coconut_type(SE) is _coconut_type else _coconut_checkable(SE))) and (_coconut.isinstance(_coconut_match_temp_29, TNode)):  #60 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, SE, 'SE', 0)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is TNode and _coconut.len(_coconut_match_temp_29) == 4 else _coconut_match_data_fields(_coconut_match_temp_29, TNode, 'TNode', 4)  #60 (line in Coconut source)
                    if (_coconut_match_temp_30 is not None) and (_coconut_match_temp_31 is not None):  #60 (line in Coconut source)
                        _coconut_match_set_name_nw = _coconut_match_temp_31[0]  #60 (line in Coconut source)
                        _coconut_match_set_name_ne = _coconut_match_temp_31[1]  #60 (line in Coconut source)
                        _coconut_match_set_name_sw = _coconut_match_temp_31[2]  #60 (line in Coconut source)
                        _coconut_match_set_name_se = _coconut_match_temp_31[3]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_1 = True  #60 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #60 (line in Coconut source)
                        _coconut_match_check_1 = None  #60 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_28, SE, 'SE', 0, ())  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                func = _coconut_match_set_name_func  #60 (line in Coconut source)
                nw = _coconut_match_set_name_nw  #60 (line in Coconut source)
                ne = _coconut_match_set_name_ne  #60 (line in Coconut source)
                sw = _coconut_match_set_name_sw  #60 (line in Coconut source)
                se = _coconut_match_set_name_se  #60 (line in Coconut source)

                return TNode(nw, ne, sw, func(se))  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tree" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tree")  #61 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_32  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #61 (line in Coconut source)

                return tree  #61 (line in Coconut source)



        if not _coconut_match_check_1:  #47 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def liftToQuad[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #47 (line in Coconut source)




if TYPE_CHECKING:  #64 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def insertByPath(path: _coconut.typing.Sequence[Quad], x: _coconut_typevar_A_3, tree: QuadTree[_coconut_typevar_A_3]) -> QuadTree[_coconut_typevar_A_3]:  #64 (line in Coconut source)
        """
    insertByPath :: [Quad] -> a -> QuadTree a -> QuadTree a
    -- unless there's a leaf on the way there
    """  #64 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #70 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 0:  #70 (line in Coconut source)
            return TLeaf(x)  #70 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #71 (line in Coconut source)
        _coconut_case_item_0 = path  #71 (line in Coconut source)
        if _coconut.isinstance(tree, TNil) and _coconut.bool():  #71 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #71 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #71 (line in Coconut source)
            _coconut_case_q_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(_coconut_case_item_0)[1:]  #71 (line in Coconut source)
            return liftToQuad(_coconut_case_q_0, _coconut_partial(insertByPath, _coconut_case_rest_0, x), emptyNode)  #71 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #72 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) >= 1:  #72 (line in Coconut source)
            _coconut_case_tree_1 = _coconut_sentinel  #72 (line in Coconut source)
            _coconut_case_q_1 = path[0]  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(path)[1:]  #72 (line in Coconut source)
            return liftToQuad(_coconut_case_q_1, _coconut_partial(insertByPath, _coconut_case_rest_1, x), _coconut_case_tree_1)  #72 (line in Coconut source)


        raise _coconut.NotImplementedError  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('1 path, x, tree', {"path": '_coconut.typing.Sequence[Quad]'})  #64 (line in Coconut source)
    def insertByPath(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)
        """
    insertByPath :: [Quad] -> a -> QuadTree a -> QuadTree a
    -- unless there's a leaf on the way there
    """  #64 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        if not _coconut_match_check_2:  #70 (line in Coconut source)
            if not TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 3 else -1  #70 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #70 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs):  #70 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #70 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[1]  #70 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_33, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_33) == 0):  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_2 = True  #70 (line in Coconut source)
                if _coconut_match_check_2:  #70 (line in Coconut source)
                    x = _coconut_match_set_name_x  #70 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #70 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], x, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #70 (line in Coconut source)

                    return TLeaf(x)  #70 (line in Coconut source)

        if not _coconut_match_check_2:  #71 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #71 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs):  #71 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #71 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[1]  #71 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2]  #71 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) >= 1) and (_coconut.isinstance(_coconut_match_temp_35, TNil)):  #71 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_34[0]  #71 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is TNil and _coconut.len(_coconut_match_temp_35) == 0 else _coconut_match_data_fields(_coconut_match_temp_35, TNil, 'TNil', 0)  #71 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #71 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut.list(_coconut_match_temp_34)[1:]  #71 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_37  #71 (line in Coconut source)
                            if not _coconut_match_kwargs:  #71 (line in Coconut source)
                                _coconut_match_check_2 = True  #71 (line in Coconut source)
                if _coconut_match_check_2:  #71 (line in Coconut source)
                    q = _coconut_match_set_name_q  #71 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #71 (line in Coconut source)
                    x = _coconut_match_set_name_x  #71 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #71 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([q] + rest, x, TNil())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #71 (line in Coconut source)

                    return _coconut_tail_call_of(liftToQuad)(q, _coconut_partial(insertByPath, rest, x), emptyNode)  #71 (line in Coconut source)

        if not _coconut_match_check_2:  #72 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tree" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #72 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #72 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tree")  #72 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) >= 1):  #72 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_38[0]  #72 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_39  #72 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_match_temp_40  #72 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut.list(_coconut_match_temp_38)[1:]  #72 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_41  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_2 = True  #72 (line in Coconut source)
            if _coconut_match_check_2:  #72 (line in Coconut source)
                q = _coconut_match_set_name_q  #72 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #72 (line in Coconut source)
                x = _coconut_match_set_name_x  #72 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #72 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #72 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([q] + rest, x, tree)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #72 (line in Coconut source)

                return _coconut_tail_call_of(liftToQuad)(q, _coconut_partial(insertByPath, rest, x), tree)  #72 (line in Coconut source)



        if _coconut_match_check_2 is False:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def insertByPath[A]', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def insertByCoord(  #75 (line in Coconut source)
    extent: Extent,  #76 (line in Coconut source)
    place: Coord,  #77 (line in Coconut source)
    x: _coconut_typevar_A_4,  #78 (line in Coconut source)
    tree: QuadTree[_coconut_typevar_A_4]  #79 (line in Coconut source)
    ) -> Maybe[QuadTree[_coconut_typevar_A_4]]:  #80 (line in Coconut source)
    """
    insertByCoord :: Extent -> Coord -> a -> QuadTree a -> Maybe (QuadTree a)
    -- Nothing if it isn't in the extent, which is the whole tree's
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(pathToCoord(extent, place).__fmap__)(_coconut_complex_partial(insertByPath, {1: x, 2: tree}, 3, ()))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertByCoord)  #75 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def lookupNodeByPath(path: _coconut.typing.Sequence[Quad], tree: QuadTree[_coconut_typevar_A_5]) -> Maybe[QuadTree[_coconut_typevar_A_5]]:  #88 (line in Coconut source)
        """
    lookupNodeByPath :: [Quad] -> QuadTree a -> Maybe (QuadTree a)
    """  #88 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #93 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 0:  #93 (line in Coconut source)
            return Just(tree)  #93 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #94 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) >= 1:  #94 (line in Coconut source)
            q = path[0]  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
            rest = _coconut.list(path)[1:]  #94 (line in Coconut source)
            return takeQuadOfTree(q, tree).__bind__(_coconut_partial(lookupNodeByPath, rest))  #95 (line in Coconut source)


        raise _coconut.NotImplementedError  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    @_coconut_match_params('1 path, tree', {"path": '_coconut.typing.Sequence[Quad]'})  #88 (line in Coconut source)
    def lookupNodeByPath(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
        """
    lookupNodeByPath :: [Quad] -> QuadTree a -> Maybe (QuadTree a)
    """  #88 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #88 (line in Coconut source)
        if not _coconut_match_check_3:  #93 (line in Coconut source)
            if not TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if 1 <= _coconut_match_args_len <= 2 else -1  #93 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 0:  #93 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tree" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  #93 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tree")  #93 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_42, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_42) == 0):  #93 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_43  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_3 = True  #93 (line in Coconut source)
                if _coconut_match_check_3:  #93 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #93 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #93 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], tree)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #93 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(tree)  #93 (line in Coconut source)

        if not _coconut_match_check_3:  #94 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #94 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #94 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tree" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0]  #94 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tree")  #94 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_44, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_44) >= 1):  #94 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_44[0]  #94 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_45  #94 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut.list(_coconut_match_temp_44)[1:]  #94 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_46  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_3 = True  #94 (line in Coconut source)
                if _coconut_match_check_3:  #94 (line in Coconut source)
                    q = _coconut_match_set_name_q  #94 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #94 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #94 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #94 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([q] + rest, tree)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)

                    return _coconut_tail_call_of(takeQuadOfTree(q, tree).__bind__)(_coconut_partial(lookupNodeByPath, rest))  #95 (line in Coconut source)



        if _coconut_match_check_3 is False:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lookupNodeByPath[A]', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)




if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def _leaf(tree: QuadTree[T.Any]) -> Maybe[T.Any]:  #98 (line in Coconut source)

        if _coconut.isinstance(tree, TLeaf):  #100 (line in Coconut source)
            x = tree.value  #100 (line in Coconut source)
            return Just(x)  #100 (line in Coconut source)
        return nothing  #101 (line in Coconut source)


else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": 'QuadTree[T.Any]', "return": 'Maybe[T.Any]'})  #98 (line in Coconut source)
    def _leaf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if not _coconut_match_check_4:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, TLeaf):  #100 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is TLeaf and _coconut.len(_coconut_match_temp_47) == 1 else _coconut_match_data_fields(_coconut_match_temp_47, TLeaf, 'TLeaf', 1)  #100 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_48[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_4 = True  #100 (line in Coconut source)
            if _coconut_match_check_4:  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #100 (line in Coconut source)

        if not _coconut_match_check_4:  #101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_4 = True  #101 (line in Coconut source)
            if _coconut_match_check_4:  #101 (line in Coconut source)

                return nothing  #101 (line in Coconut source)



        if _coconut_match_check_4 is False:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _leaf', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)




_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def lookupByPath(path: _coconut.typing.Sequence[Quad], tree: QuadTree[_coconut_typevar_A_6]) -> Maybe[_coconut_typevar_A_6]:  #104 (line in Coconut source)
    """
    lookupByPath :: [Quad] -> QuadTree a -> Maybe a
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(lookupNodeByPath(path, tree).__bind__)(_leaf)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupByPath)  #104 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def lookupByCoord(extent: Extent, place: Coord, tree: QuadTree[_coconut_typevar_A_7]) -> Maybe[_coconut_typevar_A_7]:  #111 (line in Coconut source)
    """
    lookupByCoord :: Extent -> Coord -> QuadTree a -> Maybe a
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(pathToCoord(extent, place).__bind__)(_coconut_complex_partial(lookupByPath, {1: tree}, 2, ()))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupByCoord)  #111 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #118 (line in Coconut source)

def flattenQuadTree(extent: Extent, tree: QuadTree[_coconut_typevar_A_8]) -> T.List[(_coconut.typing.Tuple[Coord, _coconut_typevar_A_8])]:  #118 (line in Coconut source)
    """
    flattenQuadTree :: Extent -> QuadTree a -> [(Coord, a)]
    -- with the lower left corner of each value
    """  #122 (line in Coconut source)
    return [((e.west, e.south), x) for e, x in flattenQuadTreeWithExtents(extent, tree)]  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenQuadTree)  #118 (line in Coconut source)


if TYPE_CHECKING:  #126 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #126 (line in Coconut source)
    def flattenQuadTreeWithExtents(extent: Extent, tree: QuadTree[_coconut_typevar_A_9]) -> T.List[(_coconut.typing.Tuple[Extent, _coconut_typevar_A_9])]:  #126 (line in Coconut source)
        """
    flattenQuadTreeWithExtents :: Extent -> QuadTree a -> [(Extent, a)]
    """  #126 (line in Coconut source)

        if _coconut.isinstance(tree, TNil):  #131 (line in Coconut source)
            return []  #131 (line in Coconut source)
        if _coconut.isinstance(tree, TLeaf):  #132 (line in Coconut source)
            x = tree.value  #132 (line in Coconut source)
            return [(extent, x),]  #132 (line in Coconut source)
        node = tree  #133 (line in Coconut source)
        return [  #133 (line in Coconut source)
            found  #134 (line in Coconut source)
            for quad, tree in zip(allQuads, node)  #135 (line in Coconut source)
            for found in flattenQuadTreeWithExtents(cutQuadOfExtent(quad, extent), tree)]  #136 (line in Coconut source)


else:  #126 (line in Coconut source)
    @_coconut_match_params('2 extent, tree', {"extent": 'Extent'})  #126 (line in Coconut source)
    def flattenQuadTreeWithExtents(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
        """
    flattenQuadTreeWithExtents :: Extent -> QuadTree a -> [(Extent, a)]
    """  #126 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #126 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
        if not _coconut_match_check_5:  #131 (line in Coconut source)
            if _coconut_match_args_len == 2:  #131 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, TNil):  #131 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is TNil and _coconut.len(_coconut_match_temp_49) == 0 else _coconut_match_data_fields(_coconut_match_temp_49, TNil, 'TNil', 0)  #131 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_5 = True  #131 (line in Coconut source)
            if _coconut_match_check_5:  #131 (line in Coconut source)

                return []  #131 (line in Coconut source)

        if not _coconut_match_check_5:  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("extent" not in _coconut_match_kwargs):  #132 (line in Coconut source)
                _coconut_match_set_name_extent = _coconut_match_args[0]  #132 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, TLeaf):  #132 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is TLeaf and _coconut.len(_coconut_match_temp_51) == 1 else _coconut_match_data_fields(_coconut_match_temp_51, TLeaf, 'TLeaf', 1)  #132 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #132 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_52[0]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_5 = True  #132 (line in Coconut source)
            if _coconut_match_check_5:  #132 (line in Coconut source)
                extent = _coconut_match_set_name_extent  #132 (line in Coconut source)
                x = _coconut_match_set_name_x  #132 (line in Coconut source)

                return [(extent, x),]  #132 (line in Coconut source)

        if not _coconut_match_check_5:  #133 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("extent" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("node" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("extent")  #133 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("node")  #133 (line in Coconut source)
                _coconut_match_set_name_extent = _coconut_match_temp_53  #133 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_match_temp_54  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_5 = True  #133 (line in Coconut source)
            if _coconut_match_check_5:  #133 (line in Coconut source)
                extent = _coconut_match_set_name_extent  #133 (line in Coconut source)
                node = _coconut_match_set_name_node  #133 (line in Coconut source)

                return [found  #134 (line in Coconut source)
                    for quad, tree in zip(allQuads, node)  #135 (line in Coconut source)
                    for found in flattenQuadTreeWithExtents(cutQuadOfExtent(quad, extent), tree)]  #136 (line in Coconut source)



        if _coconut_match_check_5 is False:  #126 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def flattenQuadTreeWithExtents[A]', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)




__all__ = [  #140 (line in Coconut source)
    "QuadTree",  #141 (line in Coconut source)
    "TNil",  #142 (line in Coconut source)
    "TLeaf",  #143 (line in Coconut source)
    "TNode",  #144 (line in Coconut source)
    "emptyTree",  #145 (line in Coconut source)
    "emptyNode",  #146 (line in Coconut source)
    "takeQuadOfTree",  #147 (line in Coconut source)
    "liftToQuad",  #148 (line in Coconut source)
    "insertByPath",  #149 (line in Coconut source)
    "insertByCoord",  #150 (line in Coconut source)
    "lookupNodeByPath",  #151 (line in Coconut source)
    "lookupByPath",  #152 (line in Coconut source)
    "lookupByCoord",  #153 (line in Coconut source)
    "flattenQuadTree",  #154 (line in Coconut source)
    "flattenQuadTreeWithExtents"]  #155 (line in Coconut source)
