#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe4f7c26a

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Text/Atom/Feed/Validate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Atom.Feed.Validate (the feed package): what's wrong with an entry's XML.

    flattenT(validateEntry(entry))
    # [(True, "required field 'id' missing from 'entry' element")]

What's found is a tree of (is it required?, message) pairs.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.Data.XML.Types import Element  #13 (line in Coconut source)
from prelude.Text.Atom.Feed.Import import children  #14 (line in Coconut source)
from prelude.Text.Atom.Feed.Import import pAttr  #14 (line in Coconut source)
from prelude.Text.Atom.Feed.Import import pAttrs  #14 (line in Coconut source)
from prelude.Text.Atom.Feed.Import import pNode  #14 (line in Coconut source)
from prelude.Text.Atom.Feed.Import import pNodes  #14 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    class _coconut_type_first_VTree(_coconut.type_first['VTree']): pass  # pyright: ignore[reportMissingTypeArgument]  #17 (line in Coconut source)
class _coconut_union_VTree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #17 (line in Coconut source)
    """
    data VTree a = VNode [a] [VTree a] | VLeaf [a]
    """  #20 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_VTree[_coconut.typing.Any]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VTree[_coconut.typing.Any]]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('VNode', 'VLeaf')  #17 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_VTree = _coconut.class_named(_coconut_py_str('VTree'))(_coconut_union_VTree)  #17 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_tuple_VNode(_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut_typevar_A_0]', '_coconut.typing.Sequence[VTree[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        pass  #21 (line in Coconut source)
    class _coconut_data_fields_VNode(_coconut_type_first_VTree, _coconut_data_tuple_VNode[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __match_args__ = ('values', 'subtrees')  #21 (line in Coconut source)
        def __new__(cls, values: '_coconut.typing.Sequence[_coconut_typevar_A_0]', subtrees: '_coconut.typing.Sequence[VTree[_coconut_typevar_A_0]]'):  #21 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def values(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_0]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def subtrees(self) -> '_coconut.typing.Sequence[VTree[_coconut_typevar_A_0]]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_VNode(_coconut.NamedTuple("VNode", [("values", '_coconut.typing.Sequence[_coconut_typevar_A_0]'), ("subtrees", '_coconut.typing.Sequence[VTree[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class VNode(_coconut_union_VTree[_coconut_typevar_A_0], _coconut_data_fields_VNode[_coconut_typevar_A_0], _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('values', 'subtrees')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        values: _coconut.typing.Sequence[_coconut_typevar_A_0]  #21 (line in Coconut source)
        subtrees: _coconut.typing.Sequence[VTree[_coconut_typevar_A_0]]  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (values, subtrees,) = _coconut.data_field_getters(2)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('values', 'subtrees'))  #21 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_tuple_VLeaf(_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        pass  #22 (line in Coconut source)
    class _coconut_data_fields_VLeaf(_coconut_type_first_VTree, _coconut_data_tuple_VLeaf[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('values',)  #22 (line in Coconut source)
        def __new__(cls, values: '_coconut.typing.Sequence[_coconut_typevar_A_0]'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def values(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_0]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_VLeaf(_coconut.NamedTuple("VLeaf", [("values", '_coconut.typing.Sequence[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class VLeaf(_coconut_union_VTree[_coconut_typevar_A_0], _coconut_data_fields_VLeaf[_coconut_typevar_A_0], _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('values',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        values: _coconut.typing.Sequence[_coconut_typevar_A_0]  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (values,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('values',))  #22 (line in Coconut source)


#: type ValidatorResult = VTree (Bool, String)
if TYPE_CHECKING:  #17 (line in Coconut source)
    _coconut_never_type_VTree: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_VNode[_coconut.typing.Any], _coconut_data_tuple_VLeaf[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #17 (line in Coconut source)
    VTree: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_VTree, VNode[_coconut_typevar_A_0], VLeaf[_coconut_typevar_A_0]]  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_VTree.__union_variants__ = (VNode, VLeaf)  #17 (line in Coconut source)
    _coconut_union_VTree.__union__ = _coconut_union_VTree  #17 (line in Coconut source)
    VTree = _coconut_union_VTree  #17 (line in Coconut source)

if TYPE_CHECKING:  #26 (line in Coconut source)
    ValidatorResult = _coconut.TypeAliasType("ValidatorResult", 'VTree[(_coconut.typing.Tuple[bool, str])]')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    ValidatorResult = _coconut_type_alias('ValidatorResult', 'VTree[(_coconut.typing.Tuple[bool, str])]', _coconut.globals())  #26 (line in Coconut source)



def advice(message: str) -> ValidatorResult:  #29 (line in Coconut source)
    """
    advice :: String -> ValidatorResult
    """  #32 (line in Coconut source)
    return VLeaf([(False, message),])  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(advice)  #29 (line in Coconut source)


def demand(message: str) -> ValidatorResult:  #36 (line in Coconut source)
    """
    demand :: String -> ValidatorResult
    """  #39 (line in Coconut source)
    return VLeaf([(True, message),])  #40 (line in Coconut source)


#: valid :: ValidatorResult
if not TYPE_CHECKING: _coconut_lazy_annotate_def(demand)  #36 (line in Coconut source)


valid: ValidatorResult = VLeaf([])  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


def mkTree(values: _coconut.typing.Sequence[(_coconut.typing.Tuple[bool, str])], subtrees: _coconut.typing.Sequence[ValidatorResult]) -> ValidatorResult:  #47 (line in Coconut source)
    """
    mkTree :: [(Bool, String)] -> [ValidatorResult] -> ValidatorResult
    """  #50 (line in Coconut source)
    return VNode(values, subtrees)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkTree)  #47 (line in Coconut source)


if TYPE_CHECKING:  #54 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #54 (line in Coconut source)
    def flattenT(tree: VTree[_coconut_typevar_A_1]) -> T.List[_coconut_typevar_A_1]:  #54 (line in Coconut source)
        """
    flattenT :: VTree a -> [a]
    """  #54 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #54 (line in Coconut source)
            if _coconut.isinstance(tree, VLeaf) or _coconut.isinstance(tree, VNode):  #54 (line in Coconut source)
                pass  #54 (line in Coconut source)
            else:  #54 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #54 (line in Coconut source)
        if _coconut.isinstance(tree, VLeaf):  #59 (line in Coconut source)
            _coconut_case_values_0 = tree.values  #59 (line in Coconut source)
            return [*_coconut_case_values_0,]  #59 (line in Coconut source)
        if _coconut.isinstance(tree, VNode):  #60 (line in Coconut source)
            _coconut_case_values_1 = tree.values  #60 (line in Coconut source)
            subtrees = tree.subtrees  #60 (line in Coconut source)
            return [*_coconut_case_values_1, *flatten(map(flattenT, subtrees))]  #60 (line in Coconut source)


        # How many there should be of each thing:


        raise _coconut.NotImplementedError  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    @_coconut_match_params('1 tree')  #54 (line in Coconut source)
    def flattenT(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
        """
    flattenT :: VTree a -> [a]
    """  #54 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        if not _coconut_match_check_0:  #59 (line in Coconut source)
            if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, VLeaf):  #59 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is VLeaf and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, VLeaf, 'VLeaf', 1)  #59 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #59 (line in Coconut source)
                        _coconut_match_set_name_values = _coconut_match_temp_1[0]  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                values = _coconut_match_set_name_values  #59 (line in Coconut source)

                return [*values,]  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, VNode):  #60 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is VNode and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, VNode, 'VNode', 2)  #60 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_values = _coconut_match_temp_3[0]  #60 (line in Coconut source)
                        _coconut_match_set_name_subtrees = _coconut_match_temp_3[1]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                values = _coconut_match_set_name_values  #60 (line in Coconut source)
                subtrees = _coconut_match_set_name_subtrees  #60 (line in Coconut source)

                return [*values, *flatten(map(flattenT, subtrees))]  #60 (line in Coconut source)






        if _coconut_match_check_0 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def flattenT[A]', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




@_coconut_tco  #66 (line in Coconut source)
def _at_most_one(found: _coconut.typing.Sequence[T.Any], thing: str, where_: str) -> ValidatorResult:  #66 (line in Coconut source)
    if len(found) > 1:  #68 (line in Coconut source)
        return _coconut_tail_call_of(demand)(f"expected at most one '{thing}' {where_}, found: {len(found)}")  #67 (line in Coconut source)
    return valid  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_most_one)  #66 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def _optional(name: str, element: Element) -> ValidatorResult:  #72 (line in Coconut source)
    return _coconut_tail_call_of(_at_most_one)(  #72 (line in Coconut source)
        pNodes(name, children(element)), name, "field in 'entry' element")  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional)  #72 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _required(name: str, element: Element, parent: str) -> ValidatorResult:  #77 (line in Coconut source)
    _coconut_case_match_to_0 = len(pNodes(name, children(element)))  #78 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
    if TYPE_CHECKING:  #79 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #79 (line in Coconut source)
    if _coconut_case_match_to_0 == 0:  #79 (line in Coconut source)
        _coconut_case_match_check_0 = True  #79 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #79 (line in Coconut source)
        return _coconut_tail_call_of(demand)(f"required field '{name}' missing from '{parent}' element")  #79 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #80 (line in Coconut source)
        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #80 (line in Coconut source)
        if _coconut_case_match_to_0 == 1:  #80 (line in Coconut source)
            _coconut_case_match_check_0 = True  #80 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #80 (line in Coconut source)
            return valid  #80 (line in Coconut source)
    if TYPE_CHECKING:  #81 (line in Coconut source)
        n = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
        assert _coconut_case_match_to_0 not in (0, 1)  #81 (line in Coconut source)
    n = _coconut_case_match_to_0  #81 (line in Coconut source)
    return _coconut_tail_call_of(demand)(f"only one '{name}' field expected in '{parent}' element, found: {n}")  #82 (line in Coconut source)


# Entries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_required)  #77 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def validateEntry(element: Element) -> ValidatorResult:  #89 (line in Coconut source)
    """
    validateEntry :: Element -> ValidatorResult
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(mkTree)([], [check(element) for check in [  #93 (line in Coconut source)
        checkEntryAuthor,  #94 (line in Coconut source)
        checkCats,  #95 (line in Coconut source)
        checkContents,  #96 (line in Coconut source)
        checkContributor,  #97 (line in Coconut source)
        checkId,  #98 (line in Coconut source)
        checkContentLink,  #99 (line in Coconut source)
        checkLinks,  #100 (line in Coconut source)
        checkPublished,  #101 (line in Coconut source)
        checkRights,  #102 (line in Coconut source)
        checkSource,  #103 (line in Coconut source)
        checkSummary,  #104 (line in Coconut source)
        checkTitle,  #105 (line in Coconut source)
        checkUpdated]])  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateEntry)  #89 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def checkEntryAuthor(element: Element) -> ValidatorResult:  #110 (line in Coconut source)
    """
    checkEntryAuthor :: Element -> ValidatorResult
    -- an entry needs an author, or a source that has one (Haskell's looks in
    --  the summary for it)
    """  #115 (line in Coconut source)
    es = children(element)  #116 (line in Coconut source)
    authors = pNodes("author", es)  #117 (line in Coconut source)
    if authors:  #118 (line in Coconut source)
        return _coconut_tail_call_of(mkTree)([], [*map(checkAuthor, authors),])  #119 (line in Coconut source)
    _coconut_case_match_to_1 = pNode("source", es)  #120 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #121 (line in Coconut source)
    if TYPE_CHECKING:  #121 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #121 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #121 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #121 (line in Coconut source)
            _coconut_case_match_check_1 = True  #121 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #121 (line in Coconut source)
        return _coconut_tail_call_of(demand)("Required 'author' element missing (no 'source' either)")  #122 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #123 (line in Coconut source)
        if TYPE_CHECKING:  #123 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #123 (line in Coconut source)
            _coconut_match_set_name_source = _coconut.unmatched  #123 (line in Coconut source)
            source = _coconut.unmatched  #123 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #123 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #123 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_5[0]  #123 (line in Coconut source)
                _coconut_case_match_check_1 = True  #123 (line in Coconut source)
        if _coconut_case_match_check_1:  #123 (line in Coconut source)
            source = _coconut_match_set_name_source  #123 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #123 (line in Coconut source)
            found = pNodes("author", children(source))  #124 (line in Coconut source)
            if found:  #126 (line in Coconut source)
                return _coconut_tail_call_of(mkTree)([], [*map(checkAuthor, found),])  #126 (line in Coconut source)
            return _coconut_tail_call_of(demand)("Required 'author' element missing")  #127 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #120 (line in Coconut source)
        if TYPE_CHECKING:  #120 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #120 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #120 (line in Coconut source)
                _coconut.match_already_handled()  #120 (line in Coconut source)
            else:  #120 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #120 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #120 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkEntryAuthor)  #110 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def checkCats(element: Element) -> ValidatorResult:  #131 (line in Coconut source)
    """
    checkCats :: Element -> ValidatorResult
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(mkTree)([], [*map(checkCat, pNodes("category", children(element))),])  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCats)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def checkContents(element: Element) -> ValidatorResult:  #138 (line in Coconut source)
    """
    checkContents :: Element -> ValidatorResult
    """  #141 (line in Coconut source)
    contents = pNodes("content", children(element))  #142 (line in Coconut source)
    return _coconut_tail_call_of(mkTree)(  #143 (line in Coconut source)
        flattenT(_at_most_one(contents, "content", "element inside 'entry'")),  #144 (line in Coconut source)
        [*map(checkContent, contents),])  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkContents)  #138 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def checkContributor(element: Element) -> ValidatorResult:  #149 (line in Coconut source)
    """
    checkContributor :: Element -> ValidatorResult
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(mkTree)([], [*map(checkPerson, pNodes("contributor", children(element))),])  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkContributor)  #149 (line in Coconut source)


def _alternates(element: Element) -> _coconut.typing.Sequence[Element]:  #156 (line in Coconut source)
    """The links to other forms of an entry, which is what a link without a rel is too."""  #157 (line in Coconut source)
    return [  #158 (line in Coconut source)
        link for link in pNodes("link", children(element))  #159 (line in Coconut source)
        if pAttr("rel", link) in (Nothing(), Just("alternate"))]  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alternates)  #156 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def checkContentLink(element: Element) -> ValidatorResult:  #164 (line in Coconut source)
    """
    checkContentLink :: Element -> ValidatorResult
    -- an entry without content has to link to it
    """  #168 (line in Coconut source)
    if pNodes("content", children(element)) or _alternates(element):  #170 (line in Coconut source)
        return valid  #170 (line in Coconut source)
    return _coconut_tail_call_of(demand)(  #171 (line in Coconut source)
            "An 'entry' element with no 'content' element must have at least one 'alternate' link")  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkContentLink)  #164 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def checkLinks(element: Element) -> ValidatorResult:  #177 (line in Coconut source)
    """
    checkLinks :: Element -> ValidatorResult
    -- two alternates can't have the same type and language
    """  #181 (line in Coconut source)
    kinds = [  #182 (line in Coconut source)
        (pAttr("type", link), pAttr("hreflang", link)) for link in _alternates(element)]  #183 (line in Coconut source)
    known = [kind for kind in kinds if Nothing() not in kind]  #185 (line in Coconut source)
    if len(set(known)) == len(known):  #187 (line in Coconut source)
        return valid  #187 (line in Coconut source)
    return _coconut_tail_call_of(demand)(  #188 (line in Coconut source)
            "An 'entry' element cannot have duplicate 'link-rel-alternate-type-hreflang' elements")  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkLinks)  #177 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def checkId(element: Element) -> ValidatorResult:  #194 (line in Coconut source)
    """
    checkId :: Element -> ValidatorResult
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(_required)("id", element, "entry")  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkId)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def checkPublished(element: Element) -> ValidatorResult:  #201 (line in Coconut source)
    """
    checkPublished :: Element -> ValidatorResult
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(_optional)("published", element)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkPublished)  #201 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def checkRights(element: Element) -> ValidatorResult:  #208 (line in Coconut source)
    """
    checkRights :: Element -> ValidatorResult
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(_optional)("rights", element)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkRights)  #208 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def checkSource(element: Element) -> ValidatorResult:  #215 (line in Coconut source)
    """
    checkSource :: Element -> ValidatorResult
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(_optional)("source", element)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkSource)  #215 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def checkSummary(element: Element) -> ValidatorResult:  #222 (line in Coconut source)
    """
    checkSummary :: Element -> ValidatorResult
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(_optional)("summary", element)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkSummary)  #222 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def checkTitle(element: Element) -> ValidatorResult:  #229 (line in Coconut source)
    """
    checkTitle :: Element -> ValidatorResult
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(_required)("title", element, "entry")  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkTitle)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def checkUpdated(element: Element) -> ValidatorResult:  #236 (line in Coconut source)
    """
    checkUpdated :: Element -> ValidatorResult
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(_required)("updated", element, "entry")  #240 (line in Coconut source)


# What's in them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkUpdated)  #236 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def checkCat(element: Element) -> ValidatorResult:  #246 (line in Coconut source)
    """
    checkCat :: Element -> ValidatorResult
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(mkTree)([], [  #250 (line in Coconut source)
        checkTerm(element),  #251 (line in Coconut source)
        _at_most_one(pAttrs("scheme", element), "scheme", "attribute"),  #252 (line in Coconut source)
        _at_most_one(pAttrs("label", element), "label", "attribute")])  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkCat)  #246 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def checkContent(element: Element) -> ValidatorResult:  #257 (line in Coconut source)
    """
    checkContent :: Element -> ValidatorResult
    """  #260 (line in Coconut source)
    types = pAttrs("type", element)  #261 (line in Coconut source)
    sources = pAttrs("src", element)  #262 (line in Coconut source)
    return _coconut_tail_call_of(mkTree)([  #263 (line in Coconut source)
            *flattenT(_at_most_one(types, "type", "attribute")),  #265 (line in Coconut source)
            *flattenT(_at_most_one(sources, "src", "attribute")),  #266 (line in Coconut source)
            *flattenT(  #267 (line in Coconut source)
                advice(  #268 (line in Coconut source)
                    "It is advisable to provide a 'type' along with a 'src' attribute")  #269 (line in Coconut source)
                if sources and not types else valid)],  #271 (line in Coconut source)
        [_check_children(types[0] if types else "text", len(children(element))),])  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkContent)  #257 (line in Coconut source)


if TYPE_CHECKING:  #278 (line in Coconut source)
    @_coconut_tco  #278 (line in Coconut source)
    def _check_children(content_type: str, child_count: int) -> ValidatorResult:  #278 (line in Coconut source)

        if content_type == "xhtml":  #280 (line in Coconut source)
            if child_count > 1:  #280 (line in Coconut source)
                _coconut_case_n_0 = child_count  #280 (line in Coconut source)
                return demand(  #280 (line in Coconut source)
                    "content with type 'xhtml' should only contain one 'div' child.")  #281 (line in Coconut source)
        if child_count > 0 and content_type in ("text", "html"):  #283 (line in Coconut source)
            _coconut_case_n_1 = child_count  #283 (line in Coconut source)
            return demand(  #283 (line in Coconut source)
                f"content with type '{content_type}' cannot have child elements, text only.")  #284 (line in Coconut source)
        return valid  #286 (line in Coconut source)


else:  #278 (line in Coconut source)
    @_coconut_tco  #278 (line in Coconut source)
    @_coconut_match_params('2 content_type, child_count', {"content_type": 'str', "child_count": 'int', "return": 'ValidatorResult'})  #278 (line in Coconut source)
    def _check_children(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #278 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #278 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #278 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #278 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #278 (line in Coconut source)
        if not _coconut_match_check_1:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                if _coconut_match_args[0] == "xhtml":  #280 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #280 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_6  #280 (line in Coconut source)
                    if not _coconut_match_kwargs:  #280 (line in Coconut source)
                        _coconut_match_check_1 = True  #280 (line in Coconut source)
            if _coconut_match_check_1:  #280 (line in Coconut source)
                n = _coconut_match_set_name_n  #280 (line in Coconut source)
                if n > 1:  #280 (line in Coconut source)

                    return _coconut_tail_call_of(demand)(  #280 (line in Coconut source)
                        "content with type 'xhtml' should only contain one 'div' child.")  #281 (line in Coconut source)
                else:  #280 (line in Coconut source)
                    _coconut_match_check_1 = False  #280 (line in Coconut source)

        if not _coconut_match_check_1:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #283 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("content_type" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("content_type")  #283 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #283 (line in Coconut source)
                _coconut_match_set_name_content_type = _coconut_match_temp_7  #283 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_8  #283 (line in Coconut source)
                if not _coconut_match_kwargs:  #283 (line in Coconut source)
                    _coconut_match_check_1 = True  #283 (line in Coconut source)
            if _coconut_match_check_1:  #283 (line in Coconut source)
                content_type = _coconut_match_set_name_content_type  #283 (line in Coconut source)
                n = _coconut_match_set_name_n  #283 (line in Coconut source)
                if n > 0 and content_type in ("text", "html"):  #283 (line in Coconut source)

                    return _coconut_tail_call_of(demand)(  #283 (line in Coconut source)
                        f"content with type '{content_type}' cannot have child elements, text only.")  #284 (line in Coconut source)
                else:  #283 (line in Coconut source)
                    _coconut_match_check_1 = False  #283 (line in Coconut source)

        if not _coconut_match_check_1:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #286 (line in Coconut source)
            if _coconut_match_args_len == 2:  #286 (line in Coconut source)
                if not _coconut_match_kwargs:  #286 (line in Coconut source)
                    _coconut_match_check_1 = True  #286 (line in Coconut source)
            if _coconut_match_check_1:  #286 (line in Coconut source)

                return valid  #286 (line in Coconut source)



        if _coconut_match_check_1 is False:  #278 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _check_children', _coconut_match_args, _coconut_match_kwargs)  #278 (line in Coconut source)




@_coconut_tco  #289 (line in Coconut source)
def checkTerm(element: Element) -> ValidatorResult:  #289 (line in Coconut source)
    """
    checkTerm :: Element -> ValidatorResult
    -- a category's term is an attribute (Haskell's looks for an element)
    """  #293 (line in Coconut source)
    _coconut_case_match_to_2 = len(pAttrs("term", element))  #294 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #295 (line in Coconut source)
    if TYPE_CHECKING:  #295 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #295 (line in Coconut source)
    if _coconut_case_match_to_2 == 0:  #295 (line in Coconut source)
        _coconut_case_match_check_2 = True  #295 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #295 (line in Coconut source)
        return _coconut_tail_call_of(demand)("required attribute 'term' missing from 'category' element")  #295 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #296 (line in Coconut source)
        if TYPE_CHECKING:  #296 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #296 (line in Coconut source)
        if _coconut_case_match_to_2 == 1:  #296 (line in Coconut source)
            _coconut_case_match_check_2 = True  #296 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #296 (line in Coconut source)
            return valid  #296 (line in Coconut source)
    if TYPE_CHECKING:  #297 (line in Coconut source)
        n = _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #297 (line in Coconut source)
        assert _coconut_case_match_to_2 not in (0, 1)  #297 (line in Coconut source)
    n = _coconut_case_match_to_2  #297 (line in Coconut source)
    return _coconut_tail_call_of(demand)(  #298 (line in Coconut source)
            f"only one 'term' attribute expected in 'category' element, found: {n}")  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkTerm)  #289 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def checkPerson(element: Element) -> ValidatorResult:  #304 (line in Coconut source)
    """
    checkPerson :: Element -> ValidatorResult
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(mkTree)(flattenT(checkName(element)), [checkEmail(element), checkUri(element)])  #308 (line in Coconut source)


#: checkAuthor :: Element -> ValidatorResult
if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkPerson)  #304 (line in Coconut source)


checkAuthor: _coconut.typing.Callable[[Element], ValidatorResult] = checkPerson  #312 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #312 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def checkName(element: Element) -> ValidatorResult:  #315 (line in Coconut source)
    """
    checkName :: Element -> ValidatorResult
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(_required)("name", element, "author")  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkName)  #315 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def checkEmail(element: Element) -> ValidatorResult:  #322 (line in Coconut source)
    """
    checkEmail :: Element -> ValidatorResult
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(_at_most_one)(pNodes("email", children(element)), "email", "in 'author' element")  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkEmail)  #322 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def checkUri(element: Element) -> ValidatorResult:  #329 (line in Coconut source)
    """
    checkUri :: Element -> ValidatorResult
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(_at_most_one)(pNodes("uri", children(element)), "uri", "in 'author' element")  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkUri)  #329 (line in Coconut source)


__all__ = [  #336 (line in Coconut source)
    "VTree",  #337 (line in Coconut source)
    "VNode",  #338 (line in Coconut source)
    "VLeaf",  #339 (line in Coconut source)
    "ValidatorResult",  #340 (line in Coconut source)
    "advice",  #341 (line in Coconut source)
    "demand",  #342 (line in Coconut source)
    "valid",  #343 (line in Coconut source)
    "mkTree",  #344 (line in Coconut source)
    "flattenT",  #345 (line in Coconut source)
    "validateEntry",  #346 (line in Coconut source)
    "checkEntryAuthor",  #347 (line in Coconut source)
    "checkCats",  #348 (line in Coconut source)
    "checkContents",  #349 (line in Coconut source)
    "checkContributor",  #350 (line in Coconut source)
    "checkContentLink",  #351 (line in Coconut source)
    "checkLinks",  #352 (line in Coconut source)
    "checkId",  #353 (line in Coconut source)
    "checkPublished",  #354 (line in Coconut source)
    "checkRights",  #355 (line in Coconut source)
    "checkSource",  #356 (line in Coconut source)
    "checkSummary",  #357 (line in Coconut source)
    "checkTitle",  #358 (line in Coconut source)
    "checkUpdated",  #359 (line in Coconut source)
    "checkCat",  #360 (line in Coconut source)
    "checkContent",  #361 (line in Coconut source)
    "checkTerm",  #362 (line in Coconut source)
    "checkAuthor",  #363 (line in Coconut source)
    "checkPerson",  #364 (line in Coconut source)
    "checkName",  #365 (line in Coconut source)
    "checkEmail",  #366 (line in Coconut source)
    "checkUri"]  #367 (line in Coconut source)
