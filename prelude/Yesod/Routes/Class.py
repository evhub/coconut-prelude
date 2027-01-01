#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd1eeef5b

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Yesod/Routes/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Routes.Class: routes as values, which can be turned into a path and back.

    @mkYesodData('''
    /            HomeR  GET
    /blog/#id    BlogR  GET POST
    /admin       AdminR:
        /        DashboardR  GET
    ''')
    union AppRoute:
        data HomeR()
        data BlogR(id: int)
        data AdminR(page: AdminRoute)

    union AdminRoute:
        data DashboardR()

    renderRoute(BlogR(3))                       # (['blog', '3'], [])
    parseRoute(AppRoute, (["admin"], []))       # Just(AdminR(DashboardR()))

Haskell makes the type from the text that Yesod.Routes.Parse describes. Here,
it's a union of your own, so that pyright knows it; that the two go together is
checked when it's first used. A constructor has a field for each of its path's
pieces, in the same order, and then one for the route inside of it, if it has
any. (Any union can be a type of routes, if it defines what mkYesodData does:
__renderRoute__, __routeAttrs__, and a static __parseRoute__.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #29 (line in Coconut source)
    import typing as T  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    try:  #29 (line in Coconut source)
        T = _coconut.typing  #29 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #29 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #29 (line in Coconut source)

from prelude.base.deriving import constructors_of  #31 (line in Coconut source)
from prelude.base.instances import method  #32 (line in Coconut source)
from prelude.base.types import Just  #33 (line in Coconut source)
from prelude.base.types import Maybe  #33 (line in Coconut source)
from prelude.base.types import Nothing  #33 (line in Coconut source)
from prelude.base.types import error  #33 (line in Coconut source)
from prelude.base.types import nothing  #33 (line in Coconut source)
from prelude.typevars import TypeForm  #34 (line in Coconut source)
from prelude.util import field_names  #35 (line in Coconut source)
from prelude.util import field_types  #35 (line in Coconut source)
from prelude.util import type_parts  #35 (line in Coconut source)
from prelude.util import unalias  #35 (line in Coconut source)
from prelude.Web.PathPieces import fromPathMultiPiece  #36 (line in Coconut source)
from prelude.Web.PathPieces import fromPathPiece  #36 (line in Coconut source)
from prelude.Web.PathPieces import toPathMultiPiece  #36 (line in Coconut source)
from prelude.Web.PathPieces import toPathPiece  #36 (line in Coconut source)
from prelude.Yesod.Routes.Parse import parseRoutes  #42 (line in Coconut source)
from prelude.Yesod.Routes.TH import Dynamic  #43 (line in Coconut source)
from prelude.Yesod.Routes.TH import Methods  #43 (line in Coconut source)
from prelude.Yesod.Routes.TH import Piece  #43 (line in Coconut source)
from prelude.Yesod.Routes.TH import Resource  #43 (line in Coconut source)
from prelude.Yesod.Routes.TH import ResourceLeaf  #43 (line in Coconut source)
from prelude.Yesod.Routes.TH import ResourceParent  #43 (line in Coconut source)
from prelude.Yesod.Routes.TH import ResourceTree  #43 (line in Coconut source)
from prelude.Yesod.Routes.TH import Static  #43 (line in Coconut source)
from prelude.Yesod.Routes.TH import Subsite  #43 (line in Coconut source)
from prelude.Yesod.Routes.TH import resourceMulti  #43 (line in Coconut source)
from prelude.Yesod.Routes.TH import resourceTreeName  #43 (line in Coconut source)
from prelude.Yesod.Routes.TH import resourceTreePieces  #43 (line in Coconut source)


#: -- a path's pieces, and a query
if TYPE_CHECKING:  #60 (line in Coconut source)
    RoutePieces = _coconut.TypeAliasType("RoutePieces", '(_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]])')  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    RoutePieces = _coconut_type_alias('RoutePieces', '(_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]])', _coconut.globals())  #60 (line in Coconut source)



# What the functions below go by:


class _Entry(_coconut.NamedTuple("_Entry", [("tree", 'ResourceTree[str]'), ("constructor", 'T.Any'), ("types", '_coconut.typing.Sequence[T.Any]')])):  #66 (line in Coconut source)
    """A route, its constructor, and the types of that one's fields."""  #67 (line in Coconut source)


    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('tree', 'constructor', 'types')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        tree: ResourceTree[str]  #66 (line in Coconut source)
        constructor: T.Any  #66 (line in Coconut source)
        types: _coconut.typing.Sequence[T.Any]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tree, constructor, types,) = _coconut.data_field_getters(3)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tree', 'constructor', 'types'))  #66 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def _entries(tp: T.Any, trees: _coconut.typing.Sequence[ResourceTree[str]]) -> _coconut.typing.Sequence[_Entry]:  #70 (line in Coconut source)
    """The routes of a union, checked against its constructors."""  #71 (line in Coconut source)
    _coconut_where_found_0 = {con.__name__: con for con in constructors_of(tp)}  #80 (line in Coconut source)
    _coconut_where_names_0 = [resourceTreeName(tree) for tree in trees]  #81 (line in Coconut source)


    if set(_coconut_where_found_0) == set(_coconut_where_names_0) and len(_coconut_where_names_0) == len(set(_coconut_where_names_0)):  #74 (line in Coconut source)
        return [_entry(tp, tree, _coconut_where_found_0[resourceTreeName(tree)]) for tree in trees]  #73 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #75 (line in Coconut source)
            f"{tp.__name__} should have these constructors: {' '.join(_coconut_where_names_0)};"  #76 (line in Coconut source)
            + f" but it has {' '.join(_coconut_where_found_0) or 'none'}")  #77 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries)  #70 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def _entry(tp: T.Any, tree: ResourceTree[str], con: T.Any) -> _Entry:  #84 (line in Coconut source)
    _coconut_where_fields_0 = field_names(con)  #92 (line in Coconut source)
    _coconut_where_wanted_0 = [  #93 (line in Coconut source)
        *(p.typ for p in resourceTreePieces(tree) if (isinstance)(p, Dynamic)),  #94 (line in Coconut source)
        *_multi_of(tree)]  #95 (line in Coconut source)
    _coconut_where_inner_0 = int(_has_inside(tree))  #97 (line in Coconut source)


    if len(_coconut_where_fields_0) == len(_coconut_where_wanted_0) + _coconut_where_inner_0 and list(_coconut_where_fields_0[:len(_coconut_where_wanted_0)]) == _coconut_where_wanted_0:  #86 (line in Coconut source)
        return _Entry(tree, con, list(field_types(con, (), owner=tp).values()))  #85 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #87 (line in Coconut source)
            f"{con.__name__} should have the fields ({', '.join(_coconut_where_wanted_0 + ['...',] * _coconut_where_inner_0)}),"  #88 (line in Coconut source)
            + f" as in its path; but it has ({', '.join(_coconut_where_fields_0)})")  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry)  #84 (line in Coconut source)


if TYPE_CHECKING:  #100 (line in Coconut source)
    def _multi_of(tree: ResourceTree[str]) -> _coconut.typing.Sequence[str]:  #100 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #100 (line in Coconut source)
            if _coconut.isinstance(tree, _coconut.unhandled_data_type(ResourceLeaf, 1)[0] or ResourceLeaf) or _coconut.isinstance(tree, _coconut.unhandled_data_type(ResourceParent, 5)[0] or ResourceParent):  #100 (line in Coconut source)
                pass  #100 (line in Coconut source)
            else:  #100 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #100 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ResourceLeaf, 'ResourceLeaf', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ResourceParent, 'ResourceParent', 5)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        if _coconut.isinstance(tree, ResourceLeaf):  #102 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(ResourceLeaf)(tree))[0]  #102 (line in Coconut source)
            _coconut_case_match_to_0 = resourceMulti(r)  #103 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #104 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #104 (line in Coconut source)
                name = _coconut.unmatched  #104 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #104 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #104 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_0[0]  #104 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_case_match_check_0:  #104 (line in Coconut source)
                name = _coconut_match_set_name_name  #104 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #104 (line in Coconut source)
                return [name,]  #104 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #105 (line in Coconut source)
                if TYPE_CHECKING:  #105 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #105 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #105 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #105 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #105 (line in Coconut source)
                    return []  #105 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #103 (line in Coconut source)
                if TYPE_CHECKING:  #103 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #103 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #103 (line in Coconut source)
                        _coconut.match_already_handled()  #103 (line in Coconut source)
                    else:  #103 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #103 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #103 (line in Coconut source)

            raise _coconut_MatchError('match resourceMulti(r):', _coconut_case_match_to_0)  #103 (line in Coconut source)

        if _coconut.isinstance(tree, ResourceParent):  #106 (line in Coconut source)
            return []  #106 (line in Coconut source)


        raise _coconut.NotImplementedError  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": 'ResourceTree[str]', "return": '_coconut.typing.Sequence[str]'})  #100 (line in Coconut source)
    def _multi_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #100 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
        if not _coconut_match_check_0:  #102 (line in Coconut source)
            if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ResourceLeaf if TYPE_CHECKING or _coconut_type(ResourceLeaf) is _coconut_type else _coconut_checkable(ResourceLeaf)):  #102 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ResourceLeaf, 'ResourceLeaf', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_3[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_0 = True  #102 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #102 (line in Coconut source)
                        _coconut_match_check_0 = None  #102 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, ResourceLeaf, 'ResourceLeaf', 1, ())  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                r = _coconut_match_set_name_r  #102 (line in Coconut source)

                _coconut_case_match_to_0 = resourceMulti(r)  #103 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
                if TYPE_CHECKING:  #104 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #104 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut.unmatched  #104 (line in Coconut source)
                    name = _coconut.unmatched  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #104 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                    if _coconut_match_temp_0 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_0[0]  #104 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #104 (line in Coconut source)
                if _coconut_case_match_check_0:  #104 (line in Coconut source)
                    name = _coconut_match_set_name_name  #104 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #104 (line in Coconut source)
                    return [name,]  #104 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #105 (line in Coconut source)
                    if TYPE_CHECKING:  #105 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #105 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #105 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #105 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #105 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #105 (line in Coconut source)
                        return []  #105 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #103 (line in Coconut source)
                    if TYPE_CHECKING:  #103 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #103 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #103 (line in Coconut source)
                            _coconut.match_already_handled()  #103 (line in Coconut source)
                        else:  #103 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_0)  #103 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_0)  #103 (line in Coconut source)

                raise _coconut_MatchError('match resourceMulti(r):', _coconut_case_match_to_0)  #103 (line in Coconut source)


        if not _coconut_match_check_0:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ResourceParent if TYPE_CHECKING or _coconut_type(ResourceParent) is _coconut_type else _coconut_checkable(ResourceParent)):  #106 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, ResourceParent, 'ResourceParent', 5)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_0 = True  #106 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #106 (line in Coconut source)
                        _coconut_match_check_0 = None  #106 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, ResourceParent, 'ResourceParent', 5, ())  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)

                return []  #106 (line in Coconut source)



        if not _coconut_match_check_0:  #100 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _multi_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #100 (line in Coconut source)




if TYPE_CHECKING:  #109 (line in Coconut source)
    def _has_inside(tree: ResourceTree[str]) -> bool:  #109 (line in Coconut source)
        """Whether the last field of a route's constructor is another route."""  #109 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #109 (line in Coconut source)
            if _coconut.isinstance(tree, _coconut.unhandled_data_type(ResourceLeaf, 1)[0] or ResourceLeaf) or _coconut.isinstance(tree, _coconut.unhandled_data_type(ResourceParent, 5)[0] or ResourceParent):  #109 (line in Coconut source)
                pass  #109 (line in Coconut source)
            else:  #109 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #109 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ResourceLeaf, 'ResourceLeaf', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ResourceParent, 'ResourceParent', 5)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        if _coconut.isinstance(tree, ResourceLeaf):  #112 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(ResourceLeaf)(tree))[0]  #112 (line in Coconut source)
            return (isinstance)(r.resourceDispatch, Subsite)  #112 (line in Coconut source)
        if _coconut.isinstance(tree, ResourceParent):  #113 (line in Coconut source)
            return True  #113 (line in Coconut source)


        raise _coconut.NotImplementedError  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": 'ResourceTree[str]', "return": 'bool'})  #109 (line in Coconut source)
    def _has_inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """Whether the last field of a route's constructor is another route."""  #109 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        if not _coconut_match_check_1:  #112 (line in Coconut source)
            if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ResourceLeaf if TYPE_CHECKING or _coconut_type(ResourceLeaf) is _coconut_type else _coconut_checkable(ResourceLeaf)):  #112 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ResourceLeaf, 'ResourceLeaf', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_7[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_1 = True  #112 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #112 (line in Coconut source)
                        _coconut_match_check_1 = None  #112 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, ResourceLeaf, 'ResourceLeaf', 1, ())  #112 (line in Coconut source)
            if _coconut_match_check_1:  #112 (line in Coconut source)
                r = _coconut_match_set_name_r  #112 (line in Coconut source)

                return (isinstance)(r.resourceDispatch, Subsite)  #112 (line in Coconut source)

        if not _coconut_match_check_1:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ResourceParent if TYPE_CHECKING or _coconut_type(ResourceParent) is _coconut_type else _coconut_checkable(ResourceParent)):  #113 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, ResourceParent, 'ResourceParent', 5)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_1 = True  #113 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #113 (line in Coconut source)
                        _coconut_match_check_1 = None  #113 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, ResourceParent, 'ResourceParent', 5, ())  #113 (line in Coconut source)
            if _coconut_match_check_1:  #113 (line in Coconut source)

                return True  #113 (line in Coconut source)



        if not _coconut_match_check_1:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _has_inside', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #109 (line in Coconut source)




class _Routes():  #116 (line in Coconut source)
    """
    A union's routes. They're looked up when they're first needed, since a
    union has no constructors yet when it's decorated, and the types of their
    fields can be declared later.
    """  #121 (line in Coconut source)

    def __init__(self, tp: T.Any, trees: _coconut.typing.Sequence[ResourceTree[str]]) -> None:  #123 (line in Coconut source)
        self.tp = tp  # NOQA (an object's fields)  #124 (line in Coconut source)
        self.trees = trees  # NOQA  #125 (line in Coconut source)
        self.found: _coconut.typing.Optional[_coconut.typing.Sequence[_Entry]] = None  # NOQA  #126 (line in Coconut source)
        self.insides: T.Dict[str, _Routes] = {}  # NOQA  #127 (line in Coconut source)


    def entries(self) -> _coconut.typing.Sequence[_Entry]:  #129 (line in Coconut source)
        if self.found is None:  #130 (line in Coconut source)
            self.found = _entries(self.tp, self.trees)  # NOQA (found out once)  #131 (line in Coconut source)
        return ([] if (__coconut_none_coalesce_0__ := self.found) is None else __coconut_none_coalesce_0__)  #132 (line in Coconut source)


    def entry_of(self, route: T.Any) -> _Entry:  #134 (line in Coconut source)
        return next((x for x in self.entries() if (isinstance)(route, x.constructor)))  #135 (line in Coconut source)


    @_coconut_tco  #137 (line in Coconut source)
    def inside(self, entry: _Entry) -> _Routes:  #137 (line in Coconut source)
        """The routes inside of one of these."""  #138 (line in Coconut source)
        return _coconut_tail_call_of(self.insides.setdefault)(resourceTreeName(entry.tree), _inside(entry.types[-1], entry.tree))  # NOQA (kept)  #139 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (kept)  #139 (line in Coconut source)

if TYPE_CHECKING:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    def _inside(tp: T.Any, tree: ResourceTree[str]) -> _Routes:  #144 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #144 (line in Coconut source)
            if _coconut.isinstance(tree, _coconut.unhandled_data_type(ResourceParent, 5)[0] or ResourceParent) or _coconut.isinstance(tree, _coconut.unhandled_data_type(ResourceLeaf, 1)[0] or ResourceLeaf):  #144 (line in Coconut source)
                pass  #144 (line in Coconut source)
            else:  #144 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #144 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, ResourceParent, 'ResourceParent', 5)  # type: _coconut_matched_fields  #146 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, ResourceLeaf, 'ResourceLeaf', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        if _coconut.isinstance(tree, ResourceParent):  #146 (line in Coconut source)
            children = _coconut.data_fields_tuple(_coconut.fields_of(ResourceParent)(tree))[4]  #146 (line in Coconut source)
            return _Routes(  #146 (line in Coconut source)
                type_parts(tp)[0], children)  #147 (line in Coconut source)
        if _coconut.isinstance(tree, ResourceLeaf):  #149 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(ResourceLeaf)(tree))[0]  #149 (line in Coconut source)
            return error(r.resourceName + " has no routes inside of it")  #149 (line in Coconut source)


        # Making a path:


        raise _coconut.NotImplementedError  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    @_coconut_match_params('2 tp, tree', {"tp": 'T.Any', "tree": 'ResourceTree[str]', "return": '_Routes'})  #144 (line in Coconut source)
    def _inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #144 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #144 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #144 (line in Coconut source)
        if not _coconut_match_check_2:  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #146 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #146 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, ResourceParent if TYPE_CHECKING or _coconut_type(ResourceParent) is _coconut_type else _coconut_checkable(ResourceParent)):  #146 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ResourceParent, 'ResourceParent', 5)  # type: _coconut_matched_fields  #146 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #146 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_11[4]  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_2 = True  #146 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #146 (line in Coconut source)
                        _coconut_match_check_2 = None  #146 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_10, ResourceParent, 'ResourceParent', 5, ())  #146 (line in Coconut source)
            if _coconut_match_check_2:  #146 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #146 (line in Coconut source)
                children = _coconut_match_set_name_children  #146 (line in Coconut source)

                return _Routes(  #146 (line in Coconut source)
                    type_parts(tp)[0], children)  #147 (line in Coconut source)

        if not _coconut_match_check_2:  #149 (line in Coconut source)
            if _coconut_match_args_len == 2:  #149 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, ResourceLeaf if TYPE_CHECKING or _coconut_type(ResourceLeaf) is _coconut_type else _coconut_checkable(ResourceLeaf)):  #149 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, ResourceLeaf, 'ResourceLeaf', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #149 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_13[0]  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_2 = True  #149 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #149 (line in Coconut source)
                        _coconut_match_check_2 = None  #149 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_12, ResourceLeaf, 'ResourceLeaf', 1, ())  #149 (line in Coconut source)
            if _coconut_match_check_2:  #149 (line in Coconut source)
                r = _coconut_match_set_name_r  #149 (line in Coconut source)

                return _coconut_tail_call_of(error)(r.resourceName + " has no routes inside of it")  #149 (line in Coconut source)






        if not _coconut_match_check_2:  #144 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inside', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #144 (line in Coconut source)




@_coconut_tco  #155 (line in Coconut source)
def _render_piece(piece: Piece[str], values: T.Any) -> str:  #155 (line in Coconut source)
    _coconut_case_match_to_1 = piece  #156 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #157 (line in Coconut source)
    if TYPE_CHECKING:  #157 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #157 (line in Coconut source)
        _coconut_match_set_name_s = _coconut.unmatched  #157 (line in Coconut source)
        s = _coconut.unmatched  #157 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Static if TYPE_CHECKING or _coconut_type(Static) is _coconut_type else _coconut_checkable(Static)):  #157 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, Static, 'Static', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #157 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_14[0]  #157 (line in Coconut source)
            _coconut_case_match_check_1 = True  #157 (line in Coconut source)
    if _coconut_case_match_check_1:  #157 (line in Coconut source)
        s = _coconut_match_set_name_s  #157 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #157 (line in Coconut source)
        return s  #157 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #158 (line in Coconut source)
        if TYPE_CHECKING:  #158 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #158 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #158 (line in Coconut source)
            name = _coconut.unmatched  #158 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Dynamic if TYPE_CHECKING or _coconut_type(Dynamic) is _coconut_type else _coconut_checkable(Dynamic)):  #158 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_1, Dynamic, 'Dynamic', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #158 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_15[0]  #158 (line in Coconut source)
                _coconut_case_match_check_1 = True  #158 (line in Coconut source)
        if _coconut_case_match_check_1:  #158 (line in Coconut source)
            name = _coconut_match_set_name_name  #158 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #158 (line in Coconut source)
            return _coconut_tail_call_of(toPathPiece)(values[name])  #158 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #156 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Static, 1)[0] or Static) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Dynamic, 1)[0] or Dynamic):  #156 (line in Coconut source)
                _coconut.match_already_handled()  #156 (line in Coconut source)
            else:  #156 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #156 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #156 (line in Coconut source)

    raise _coconut_MatchError('match piece:', _coconut_case_match_to_1)  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_piece)  #155 (line in Coconut source)


def _render(routes: _Routes, route: T.Any) -> RoutePieces:  #161 (line in Coconut source)
    _coconut_where_entry_0 = routes.entry_of(route)  #167 (line in Coconut source)
    _coconut_where_values_0 = dict(zip(field_names(route), tuple(route)))  #168 (line in Coconut source)
    _coconut_where_more_0, _coconut_where_query_0 = _render_rest(routes, _coconut_where_entry_0, tuple(route))  #169 (line in Coconut source)


    return (([*(_render_piece(p, _coconut_where_values_0) for p in resourceTreePieces(_coconut_where_entry_0.tree)), *_coconut_where_more_0], _coconut_where_query_0))  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #161 (line in Coconut source)


if TYPE_CHECKING:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def _render_rest(routes: _Routes, entry: _Entry, values: T.Tuple[T.Any, ...]) -> RoutePieces:  #172 (line in Coconut source)
        """What comes after the pieces of a route's path."""  #172 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, ResourceParent, 'ResourceParent', 5)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, ResourceLeaf, 'ResourceLeaf', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Resource, 'Resource', 5)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Subsite, 'Subsite', 2)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, ResourceLeaf, 'ResourceLeaf', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Resource, 'Resource', 5)  # type: _coconut_matched_fields  #185 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Methods, 'Methods', 2)  # type: _coconut_matched_fields  #185 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((values,)))  #175 (line in Coconut source)
        _coconut_case_item_0 = values  #175 (line in Coconut source)
        if _coconut.isinstance(entry, _Entry) and _coconut.isinstance(entry.tree, ResourceParent) and _coconut.bool():  #177 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #175 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #175 (line in Coconut source)
            _coconut_case_entry_0 = entry  #175 (line in Coconut source)
            _coconut_case_inside_0 = _coconut_case_item_0[-1]  # pyright: ignore[reportGeneralTypeIssues]  #175 (line in Coconut source)
            return _render(routes.inside(_coconut_case_entry_0), _coconut_case_inside_0)  #179 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((values,)))  #180 (line in Coconut source)
        _coconut_case_item_1 = values  #180 (line in Coconut source)
        if _coconut.isinstance(entry, _Entry) and _coconut.isinstance(entry.tree, ResourceLeaf) and _coconut.bool():  #182 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(ResourceLeaf)(entry.tree))[0]  #182 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Resource)  #182 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Resource)(_coconut_case_item_2))[2]  #182 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Subsite)  #182 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #180 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #180 (line in Coconut source)
            _coconut_case_inside_1 = _coconut_case_item_1[-1]  # pyright: ignore[reportGeneralTypeIssues]  #180 (line in Coconut source)
            return renderRoute(_coconut_case_inside_1)  #184 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((values,)))  #185 (line in Coconut source)
        _coconut_case_item_4 = values  #185 (line in Coconut source)
        if _coconut.isinstance(entry, _Entry) and _coconut.isinstance(entry.tree, ResourceLeaf) and _coconut.bool():  #187 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(ResourceLeaf)(entry.tree))[0]  #187 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Resource)  #187 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(Resource)(_coconut_case_item_5))[2]  #187 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Methods)  #187 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(Methods)(_coconut_case_item_6))[0]  #187 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Just)  #187 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #185 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) >= 1  #185 (line in Coconut source)
            rest = _coconut_case_item_4[-1]  # pyright: ignore[reportGeneralTypeIssues]  #185 (line in Coconut source)
            return (toPathMultiPiece(rest), [])  #189 (line in Coconut source)
        return ([], [])  #190 (line in Coconut source)


else:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    @_coconut_match_params('3 routes, entry, values', {"routes": '_Routes', "entry": '_Entry', "values": 'T.Tuple[T.Any, ...]', "return": 'RoutePieces'})  #172 (line in Coconut source)
    def _render_rest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)
        """What comes after the pieces of a route's path."""  #172 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #172 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #172 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
        if not TYPE_CHECKING:  #172 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_temp_17 = _coconut_sentinel  #172 (line in Coconut source)
        if not _coconut_match_check_3:  #175 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("routes" not in _coconut_match_kwargs) and ("entry" not in _coconut_match_kwargs):  #175 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[2]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)):  #175 (line in Coconut source)
                    _coconut_match_set_name_routes = _coconut_match_args[0]  #175 (line in Coconut source)
                    _coconut_match_set_name_entry = _coconut_match_args[1]  #175 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #175 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[2]), _coconut_match_args[2])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[2]) is not _coconut.list else _coconut_match_args[2]  #175 (line in Coconut source)
                    if (  #175 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_18,  #176 (line in Coconut source)
                        _Entry)) and (_coconut.len(_coconut_match_temp_19) >= 1):  #177 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Entry and _coconut.len(_coconut_match_temp_18) == 3 else _coconut_match_data_fields(_coconut_match_temp_18, _Entry, '_Entry', 3)  #175 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_19[-1]  #175 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #175 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_temp_20[0]  #175 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_21, ResourceParent if TYPE_CHECKING or _coconut_type(ResourceParent) is _coconut_type else _coconut_checkable(ResourceParent)):  #175 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, ResourceParent, 'ResourceParent', 5)  # type: _coconut_matched_fields  #175 (line in Coconut source)
                                if _coconut_match_temp_22 is not None:  #175 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                                        _coconut_match_check_3 = True  #175 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #175 (line in Coconut source)
                                    _coconut_match_check_3 = None  #175 (line in Coconut source)
                                    _coconut_match_left_out_3 = (_coconut_match_temp_21, ResourceParent, 'ResourceParent', 5, ())  #175 (line in Coconut source)
            if _coconut_match_check_3:  #175 (line in Coconut source)
                routes = _coconut_match_set_name_routes  #175 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #175 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #175 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #175 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #175 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types))):  #175 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(routes, _Entry(ResourceParent(_, _, _, _, _), _, _) as entry, (*_, inside))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #175 (line in Coconut source)

                return _coconut_tail_call_of(_render)(routes.inside(entry), inside)  #179 (line in Coconut source)

        if not _coconut_match_check_3:  #180 (line in Coconut source)
            if _coconut_match_args_len == 3:  #180 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[2]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)):  #180 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #180 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[2]), _coconut_match_args[2])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[2]) is not _coconut.list else _coconut_match_args[2]  #180 (line in Coconut source)
                    if (  #180 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_23,  #181 (line in Coconut source)
                        _Entry)) and (_coconut.len(_coconut_match_temp_24) >= 1):  #182 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Entry and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, _Entry, '_Entry', 3)  #180 (line in Coconut source)
                        _coconut_match_set_name_inside = _coconut_match_temp_24[-1]  #180 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #180 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_temp_25[0]  #180 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_26, ResourceLeaf if TYPE_CHECKING or _coconut_type(ResourceLeaf) is _coconut_type else _coconut_checkable(ResourceLeaf)):  #180 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_26, ResourceLeaf, 'ResourceLeaf', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                                if _coconut_match_temp_16 is not None:  #180 (line in Coconut source)
                                    _coconut_match_temp_27 = _coconut_match_temp_16[0]  #180 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_27, Resource if TYPE_CHECKING or _coconut_type(Resource) is _coconut_type else _coconut_checkable(Resource)):  #180 (line in Coconut source)
                                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_27, Resource, 'Resource', 5)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                                        if _coconut_match_temp_17 is not None:  #180 (line in Coconut source)
                                            _coconut_match_temp_28 = _coconut_match_temp_17[2]  #180 (line in Coconut source)
                                            if _coconut.isinstance(_coconut_match_temp_28, Subsite if TYPE_CHECKING or _coconut_type(Subsite) is _coconut_type else _coconut_checkable(Subsite)):  #180 (line in Coconut source)
                                                _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Subsite, 'Subsite', 2)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                                                if _coconut_match_temp_29 is not None:  #180 (line in Coconut source)
                                                    if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                                        _coconut_match_check_3 = True  #180 (line in Coconut source)
                                                elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #180 (line in Coconut source)
                                                    _coconut_match_check_3 = None  #180 (line in Coconut source)
                                                    _coconut_match_left_out_3 = (_coconut_match_temp_28, Subsite, 'Subsite', 2, ())  #180 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #180 (line in Coconut source)
                                            _coconut_match_check_3 = None  #180 (line in Coconut source)
                                            _coconut_match_left_out_3 = (_coconut_match_temp_27, Resource, 'Resource', 5, ())  #180 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #180 (line in Coconut source)
                                    _coconut_match_check_3 = None  #180 (line in Coconut source)
                                    _coconut_match_left_out_3 = (_coconut_match_temp_26, ResourceLeaf, 'ResourceLeaf', 1, ())  #180 (line in Coconut source)
            if _coconut_match_check_3:  #180 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #180 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #180 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #180 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types))):  #180 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _Entry(ResourceLeaf(Resource(_, _, Subsite(_, _), _, _)), _, _), (*_, inside))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #180 (line in Coconut source)

                return _coconut_tail_call_of(renderRoute)(inside)  #184 (line in Coconut source)

        if not _coconut_match_check_3:  #185 (line in Coconut source)
            if _coconut_match_args_len == 3:  #185 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[2]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)):  #185 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #185 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[2]), _coconut_match_args[2])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[2]) is not _coconut.list else _coconut_match_args[2]  #185 (line in Coconut source)
                    if (  #185 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_30,  #186 (line in Coconut source)
                        _Entry)) and (_coconut.len(_coconut_match_temp_31) >= 1):  #187 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is _Entry and _coconut.len(_coconut_match_temp_30) == 3 else _coconut_match_data_fields(_coconut_match_temp_30, _Entry, '_Entry', 3)  #185 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_31[-1]  #185 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #185 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_temp_32[0]  #185 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_16 is _coconut_match_temp_33 or  #185 (line in Coconut source)
                                _coconut.isinstance(_coconut_match_temp_33, ResourceLeaf if TYPE_CHECKING or _coconut_type(ResourceLeaf) is _coconut_type else _coconut_checkable(ResourceLeaf))):  #187 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, ResourceLeaf, 'ResourceLeaf', 1) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_33 else _coconut_match_temp_33  # type: _coconut_matched_fields  #185 (line in Coconut source)
                                if _coconut_match_temp_34 is not None:  #185 (line in Coconut source)
                                    _coconut_match_temp_35 = _coconut_match_temp_34[0]  #185 (line in Coconut source)
                                    if (not TYPE_CHECKING and _coconut_match_temp_17 is _coconut_match_temp_35 or  #185 (line in Coconut source)
                                        _coconut.isinstance(_coconut_match_temp_35, Resource if TYPE_CHECKING or _coconut_type(Resource) is _coconut_type else _coconut_checkable(Resource))):  #187 (line in Coconut source)
                                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Resource, 'Resource', 5) if TYPE_CHECKING or _coconut_match_temp_17 is not _coconut_match_temp_35 else _coconut_match_temp_35  # type: _coconut_matched_fields  #185 (line in Coconut source)
                                        if _coconut_match_temp_36 is not None:  #185 (line in Coconut source)
                                            _coconut_match_temp_37 = _coconut_match_temp_36[2]  #185 (line in Coconut source)
                                            if _coconut.isinstance(_coconut_match_temp_37, Methods if TYPE_CHECKING or _coconut_type(Methods) is _coconut_type else _coconut_checkable(Methods)):  #185 (line in Coconut source)
                                                _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Methods, 'Methods', 2)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                                                if _coconut_match_temp_38 is not None:  #185 (line in Coconut source)
                                                    _coconut_match_temp_39 = _coconut_match_temp_38[0]  #185 (line in Coconut source)
                                                    if _coconut.isinstance(_coconut_match_temp_39, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #185 (line in Coconut source)
                                                        _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, Just, 'Just', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                                                        if _coconut_match_temp_40 is not None:  #185 (line in Coconut source)
                                                            if not _coconut_match_kwargs:  #185 (line in Coconut source)
                                                                _coconut_match_check_3 = True  #185 (line in Coconut source)
                                                        elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #185 (line in Coconut source)
                                                            _coconut_match_check_3 = None  #185 (line in Coconut source)
                                                            _coconut_match_left_out_3 = (_coconut_match_temp_39, Just, 'Just', 1, ())  #185 (line in Coconut source)
                                                elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #185 (line in Coconut source)
                                                    _coconut_match_check_3 = None  #185 (line in Coconut source)
                                                    _coconut_match_left_out_3 = (_coconut_match_temp_37, Methods, 'Methods', 2, ())  #185 (line in Coconut source)
                                        elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #185 (line in Coconut source)
                                            _coconut_match_check_3 = None  #185 (line in Coconut source)
                                            _coconut_match_left_out_3 = (_coconut_match_temp_35, Resource, 'Resource', 5, ())  #185 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #185 (line in Coconut source)
                                    _coconut_match_check_3 = None  #185 (line in Coconut source)
                                    _coconut_match_left_out_3 = (_coconut_match_temp_33, ResourceLeaf, 'ResourceLeaf', 1, ())  #185 (line in Coconut source)
            if _coconut_match_check_3:  #185 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #185 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #185 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #185 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types))):  #185 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _Entry(ResourceLeaf(Resource(_, _, Methods(Just(_), _), _, _)), _, _), (*_, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #185 (line in Coconut source)

                return (toPathMultiPiece(rest), [])  #189 (line in Coconut source)

        if not _coconut_match_check_3:  #190 (line in Coconut source)
            if _coconut_match_args_len == 3:  #190 (line in Coconut source)
                if not _coconut_match_kwargs:  #190 (line in Coconut source)
                    _coconut_match_check_3 = True  #190 (line in Coconut source)
            if _coconut_match_check_3:  #190 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #190 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #190 (line in Coconut source)

                return ([], [])  #190 (line in Coconut source)



        if not _coconut_match_check_3:  #172 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_rest', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #172 (line in Coconut source)




def _last(route: T.Any) -> T.Any:  #193 (line in Coconut source)
    return tuple(route)[-1]  #193 (line in Coconut source)


# Finding the route of a path:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last)  #193 (line in Coconut source)


class _coconut_union_Match(_coconut.union_base):  #199 (line in Coconut source)
    """
    Where a path leads to: a route, which has the handlers of a resource, or a
    subsite's route, which the rest of the path is for. The arguments are all of
    the route's fields, from the outside in, and what the handler is given.
    """  #204 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    if TYPE_CHECKING:  #199 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[MatchedRoute], _coconut.typing.Type[MatchedSubsite]], ...]]'  #199 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Match]]'  #199 (line in Coconut source)
    else:  #199 (line in Coconut source)
        _coconut_union_variants = ('MatchedRoute', 'MatchedSubsite')  #199 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Match = _coconut.class_named(_coconut_py_str('Match'))(_coconut_union_Match)  #199 (line in Coconut source)
class MatchedRoute(_coconut_union_Match, _coconut.NamedTuple("MatchedRoute", [("resource", 'Resource[str]'), ("args", '_coconut.typing.Sequence[T.Any]'), ("route", 'T.Any')]), _coconut.union_variant):  #205 (line in Coconut source)
    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ('resource', 'args', 'route')  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        resource: Resource[str]  #205 (line in Coconut source)
        args: _coconut.typing.Sequence[T.Any]  #205 (line in Coconut source)
        route: T.Any  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resource, args, route,) = _coconut.data_field_getters(3)  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resource', 'args', 'route'))  #205 (line in Coconut source)

class MatchedSubsite(_coconut_union_Match, _coconut.NamedTuple("MatchedSubsite", [("resource", 'Resource[str]'), ("args", '_coconut.typing.Sequence[T.Any]'), ("tp", 'T.Any'), ("rest", '_coconut.typing.Sequence[str]'), ("toRoute", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #207 (line in Coconut source)
    __slots__ = ()  #207 (line in Coconut source)
    _coconut_is_data = True  #207 (line in Coconut source)
    __match_args__ = ('resource', 'args', 'tp', 'rest', 'toRoute')  #207 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #207 (line in Coconut source)
    def __eq__(self, other):  #207 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #207 (line in Coconut source)
    def __hash__(self):  #207 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #207 (line in Coconut source)
    if not TYPE_CHECKING:  #207 (line in Coconut source)
        resource: Resource[str]  #207 (line in Coconut source)
        args: _coconut.typing.Sequence[T.Any]  #207 (line in Coconut source)
        tp: T.Any  #207 (line in Coconut source)
        rest: _coconut.typing.Sequence[str]  #207 (line in Coconut source)
        toRoute: _coconut.typing.Callable[[T.Any], T.Any]  #207 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #207 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #207 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #207 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #207 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #207 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resource, args, tp, rest, toRoute,) = _coconut.data_field_getters(5)  #207 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #207 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resource', 'args', 'tp', 'rest', 'toRoute'))  #207 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    Match: _coconut.typing.TypeAlias = MatchedRoute | MatchedSubsite  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    _coconut_union_Match.__union_variants__ = (MatchedRoute, MatchedSubsite)  #199 (line in Coconut source)
    _coconut_union_Match.__union__ = _coconut_union_Match  #199 (line in Coconut source)
    Match = _coconut_union_Match  #199 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def _parse_pieces(  #216 (line in Coconut source)
    expected: _coconut.typing.Sequence[Piece[str]],  #217 (line in Coconut source)
    types: _coconut.typing.Sequence[T.Any],  #218 (line in Coconut source)
    pieces: _coconut.typing.Sequence[str]) -> _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]]:  #219 (line in Coconut source)
    """The values of a path's first pieces, or None if it's not this path."""  #221 (line in Coconut source)
    if len(pieces) < len(expected) or any(  #224 (line in Coconut source)
            (p != s.piece for s, p in zip(expected, pieces) if (isinstance)(s, Static))):  #226 (line in Coconut source)
        return None  #222 (line in Coconut source)
    return _coconut_tail_call_of(_all_just)([  #228 (line in Coconut source)
                fromPathPiece(tp, s)  #230 (line in Coconut source)
                for tp, s in zip(  #231 (line in Coconut source)
                    types,  #232 (line in Coconut source)
                    [s for p, s in zip(expected, pieces) if (isinstance)(p, Dynamic)])])  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_pieces)  #216 (line in Coconut source)


def _all_just(xs: _coconut.typing.Sequence[Maybe[T.Any]]) -> _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]]:  #240 (line in Coconut source)
    return (None if nothing in xs else [T.cast(T.Any, x).x for x in xs])  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_just)  #240 (line in Coconut source)


def _find(  #245 (line in Coconut source)
    routes: _Routes,  #246 (line in Coconut source)
    pieces: _coconut.typing.Sequence[str],  #247 (line in Coconut source)
    before: _coconut.typing.Sequence[T.Any],  #248 (line in Coconut source)
    wrap: _coconut.typing.Callable[[T.Any], T.Any]  #249 (line in Coconut source)
    ) -> Maybe[Match]:  #250 (line in Coconut source)
    _coconut_where_found_1 = (  #252 (line in Coconut source)
        _try(routes, entry, args, pieces[len(expected):], before, wrap)  #253 (line in Coconut source)
        for entry in routes.entries()  #254 (line in Coconut source)
        for expected in [resourceTreePieces(entry.tree),]  #255 (line in Coconut source)
        for args in [_parse_pieces(expected, entry.types, pieces),]  #256 (line in Coconut source)
        if args is not None  #257 (line in Coconut source)
        if not (isinstance)(entry.tree, ResourceLeaf)  #258 (line in Coconut source)
        or _is_whole(entry, pieces[len(expected):]))  #259 (line in Coconut source)


    return next(_coconut_where_found_1, nothing)  #251 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #245 (line in Coconut source)


def _is_whole(entry: _Entry, rest: _coconut.typing.Sequence[str]) -> bool:  #263 (line in Coconut source)
    """Whether the rest of a path can be this route's."""  #264 (line in Coconut source)
    _coconut_case_match_to_2 = T.cast(T.Any, entry.tree).resource.resourceDispatch  #265 (line in Coconut source)
    if not TYPE_CHECKING:  #266 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_sentinel  #266 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #266 (line in Coconut source)
    if TYPE_CHECKING:  #266 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #266 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Subsite if TYPE_CHECKING or _coconut_type(Subsite) is _coconut_type else _coconut_checkable(Subsite)):  #266 (line in Coconut source)
        _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_2, Subsite, 'Subsite', 2)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        if _coconut_match_temp_42 is not None:  #266 (line in Coconut source)
            _coconut_case_match_check_2 = True  #266 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #266 (line in Coconut source)
        return True  #266 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #267 (line in Coconut source)
        if not TYPE_CHECKING:  #267 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_2, Methods if TYPE_CHECKING or _coconut_type(Methods) is _coconut_type else _coconut_checkable(Methods))  #267 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #267 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Methods if TYPE_CHECKING or _coconut_type(Methods) is _coconut_type else _coconut_checkable(Methods))):  #267 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_2, Methods, 'Methods', 2)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                if _coconut_match_temp_41 is not None:  #267 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_41[0]  #267 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #267 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #267 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #267 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #267 (line in Coconut source)
            return not rest  #267 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #268 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #268 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #268 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Methods if TYPE_CHECKING or _coconut_type(Methods) is _coconut_type else _coconut_checkable(Methods))):  #268 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_fields(_coconut_case_match_to_2, Methods, 'Methods', 2) if TYPE_CHECKING or _coconut_match_temp_41 is not _coconut_case_match_to_2 else _coconut_case_match_to_2  # type: _coconut_matched_fields  #268 (line in Coconut source)
                if _coconut_match_temp_45 is not None:  #268 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45[0]  #268 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_46, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #268 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, Just, 'Just', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                        if _coconut_match_temp_47 is not None:  #268 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #268 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #268 (line in Coconut source)
            return fromPathMultiPiece(entry.types[-1], rest) != nothing  #268 (line in Coconut source)
    return False  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_whole)  #263 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def _try(  #272 (line in Coconut source)
    routes: _Routes,  #273 (line in Coconut source)
    entry: _Entry,  #274 (line in Coconut source)
    args: _coconut.typing.Sequence[T.Any],  #275 (line in Coconut source)
    rest: _coconut.typing.Sequence[str],  #276 (line in Coconut source)
    before: _coconut.typing.Sequence[T.Any],  #277 (line in Coconut source)
    wrap: _coconut.typing.Callable[[T.Any], T.Any]  #278 (line in Coconut source)
    ) -> Maybe[Match]:  #279 (line in Coconut source)
    _coconut_case_match_to_3 = entry.tree  #280 (line in Coconut source)
    if not TYPE_CHECKING:  #281 (line in Coconut source)
        _coconut_match_temp_48 = _coconut_sentinel  #281 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #281 (line in Coconut source)
    if TYPE_CHECKING:  #281 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #281 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, ResourceParent if TYPE_CHECKING or _coconut_type(ResourceParent) is _coconut_type else _coconut_checkable(ResourceParent)):  #281 (line in Coconut source)
        _coconut_match_temp_49 = _coconut_match_fields(_coconut_case_match_to_3, ResourceParent, 'ResourceParent', 5)  # type: _coconut_matched_fields  #281 (line in Coconut source)
        if _coconut_match_temp_49 is not None:  #281 (line in Coconut source)
            _coconut_case_match_check_3 = True  #281 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #281 (line in Coconut source)
        return _coconut_tail_call_of(_find)(  #281 (line in Coconut source)
            routes.inside(entry),  #282 (line in Coconut source)
            rest,  #283 (line in Coconut source)
            [*before, *args],  #284 (line in Coconut source)
            lambda route: wrap(entry.constructor(*args, route)))  #285 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #287 (line in Coconut source)
        if not TYPE_CHECKING:  #287 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_3, ResourceLeaf if TYPE_CHECKING or _coconut_type(ResourceLeaf) is _coconut_type else _coconut_checkable(ResourceLeaf))  #287 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #287 (line in Coconut source)
            if TYPE_CHECKING:  #287 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #287 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #287 (line in Coconut source)
                r = _coconut.unmatched  #287 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, ResourceLeaf if TYPE_CHECKING or _coconut_type(ResourceLeaf) is _coconut_type else _coconut_checkable(ResourceLeaf))):  #287 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_fields(_coconut_case_match_to_3, ResourceLeaf, 'ResourceLeaf', 1)  # type: _coconut_matched_fields  #287 (line in Coconut source)
                if _coconut_match_temp_48 is not None:  #287 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_48[0]  #287 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_48[0]  #287 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_50, Resource if TYPE_CHECKING or _coconut_type(Resource) is _coconut_type else _coconut_checkable(Resource)):  #287 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, Resource, 'Resource', 5)  # type: _coconut_matched_fields  #287 (line in Coconut source)
                        if _coconut_match_temp_51 is not None:  #287 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut_match_temp_51[2]  #287 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_52, Subsite if TYPE_CHECKING or _coconut_type(Subsite) is _coconut_type else _coconut_checkable(Subsite)):  #287 (line in Coconut source)
                                _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, Subsite, 'Subsite', 2)  # type: _coconut_matched_fields  #287 (line in Coconut source)
                                if _coconut_match_temp_53 is not None:  #287 (line in Coconut source)
                                    _coconut_case_match_check_3 = True  #287 (line in Coconut source)
            if _coconut_case_match_check_3:  #287 (line in Coconut source)
                r = _coconut_match_set_name_r  #287 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #287 (line in Coconut source)
            if TYPE_CHECKING:  #287 (line in Coconut source)
                assert _coconut.isinstance(r, Resource)  #287 (line in Coconut source)
            return _coconut_tail_call_of(Just)(  #287 (line in Coconut source)
                MatchedSubsite(  #288 (line in Coconut source)
                    r,  #289 (line in Coconut source)
                    [*before, *args],  #290 (line in Coconut source)
                    entry.types[-1],  #291 (line in Coconut source)
                    rest,  #292 (line in Coconut source)
                    lambda route: wrap(entry.constructor(*args, route))))  #293 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #296 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #296 (line in Coconut source)
            if TYPE_CHECKING:  #296 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #296 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #296 (line in Coconut source)
                r = _coconut.unmatched  #296 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, ResourceLeaf if TYPE_CHECKING or _coconut_type(ResourceLeaf) is _coconut_type else _coconut_checkable(ResourceLeaf))):  #296 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_3, ResourceLeaf, 'ResourceLeaf', 1) if TYPE_CHECKING or _coconut_match_temp_48 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #296 (line in Coconut source)
                if _coconut_match_temp_54 is not None:  #296 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_54[0]  #296 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #296 (line in Coconut source)
            if _coconut_case_match_check_3:  #296 (line in Coconut source)
                r = _coconut_match_set_name_r  #296 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #296 (line in Coconut source)
            _coconut_where_multi_0 = ([]  #299 (line in Coconut source)
                if resourceMulti(r) == nothing  #301 (line in Coconut source)
                else [T.cast(T.Any, fromPathMultiPiece(entry.types[-1], rest)).x,])  #302 (line in Coconut source)
            _coconut_where_all_args_0 = [*args, *_coconut_where_multi_0]  #304 (line in Coconut source)


            # The type classes:


            return _coconut_tail_call_of(Just)(  #296 (line in Coconut source)
                MatchedRoute(r, [*before, *_coconut_where_all_args_0], wrap(entry.constructor(*_coconut_where_all_args_0))))  #297 (line in Coconut source)

    if _coconut_case_match_check_3 is False:  #280 (line in Coconut source)
        if TYPE_CHECKING:  #280 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #280 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(ResourceParent, 5)[0] or ResourceParent) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(ResourceLeaf, 1)[0] or ResourceLeaf):  #280 (line in Coconut source)
                _coconut.match_already_handled()  #280 (line in Coconut source)
            else:  #280 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #280 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #280 (line in Coconut source)

    raise _coconut_MatchError('match entry.tree:', _coconut_case_match_to_3)  #280 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_try)  #272 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def renderRoute(route: T.Any) -> RoutePieces:  #310 (line in Coconut source)
    """
    renderRoute :: RenderRoute a => Route a -> ([Text], [(Text, Text)])
    -- a route's path and query
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(method(route, "__renderRoute__"))()  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderRoute)  #310 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #318 (line in Coconut source)

@_coconut_tco  #321 (line in Coconut source)
def parseRoute(tp: TypeForm[_coconut_typevar_A_0], path: RoutePieces) -> Maybe[_coconut_typevar_A_0]:  #318 (line in Coconut source)
    """
    parseRoute :: ParseRoute a => ([Text], [(Text, Text)]) -> Maybe (Route a)
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(method(unalias(tp), "__parseRoute__"))(path)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRoute)  #318 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def routeAttrs(route: T.Any) -> T.AbstractSet[str]:  #325 (line in Coconut source)
    """
    routeAttrs :: RouteAttrs a => Route a -> Set Text
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(method(route, "__routeAttrs__"))()  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(routeAttrs)  #325 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def matchRoute(tp: T.Any, pieces: _coconut.typing.Sequence[str]) -> Maybe[Match]:  #332 (line in Coconut source)
    """Where a path of a type of routes that mkYesodData made leads to."""  #333 (line in Coconut source)
    return _coconut_tail_call_of(_find)(routesOf(tp), pieces, [], ident)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchRoute)  #332 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def routesOf(tp: T.Any) -> _Routes:  #337 (line in Coconut source)
    """The routes that mkYesodData gave to a type."""  #338 (line in Coconut source)
    if (__coconut_none_coalesce_1__ := getattr(unalias(tp), "__yesodRoutes__", None)) is None:  #340 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"{tp!r} has no routes: it needs @mkYesodData")  #341 (line in Coconut source)
    return __coconut_none_coalesce_1__  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(routesOf)  #337 (line in Coconut source)


def handlerNames(routes: _Routes) -> _coconut.typing.Sequence[str]:  #345 (line in Coconut source)
    """The names of the handlers that some routes need."""  #346 (line in Coconut source)
    return [  #347 (line in Coconut source)
        name  #348 (line in Coconut source)
        for entry in routes.entries()  #349 (line in Coconut source)
        for name in (  #350 (line in Coconut source)
            resourceHandlers(entry.tree.resource)  #351 (line in Coconut source)
            if (isinstance)(entry.tree, ResourceLeaf)  #352 (line in Coconut source)
            else handlerNames(routes.inside(entry)))]  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handlerNames)  #345 (line in Coconut source)


def resourceHandlers(r: Resource[str]) -> _coconut.typing.Sequence[str]:  #358 (line in Coconut source)
    """The names of a route's handlers, or of the function that gets its subsite."""  #359 (line in Coconut source)
    _coconut_case_match_to_4 = r.resourceDispatch  #360 (line in Coconut source)
    if not TYPE_CHECKING:  #361 (line in Coconut source)
        _coconut_match_temp_55 = _coconut_sentinel  #361 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #361 (line in Coconut source)
    if TYPE_CHECKING:  #361 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #361 (line in Coconut source)
        _coconut_match_set_name_getter = _coconut.unmatched  #361 (line in Coconut source)
        getter = _coconut.unmatched  #361 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Subsite if TYPE_CHECKING or _coconut_type(Subsite) is _coconut_type else _coconut_checkable(Subsite)):  #361 (line in Coconut source)
        _coconut_match_temp_56 = _coconut_match_fields(_coconut_case_match_to_4, Subsite, 'Subsite', 2)  # type: _coconut_matched_fields  #361 (line in Coconut source)
        if _coconut_match_temp_56 is not None:  #361 (line in Coconut source)
            _coconut_match_set_name_getter = _coconut_match_temp_56[1]  #361 (line in Coconut source)
            _coconut_case_match_check_4 = True  #361 (line in Coconut source)
    if _coconut_case_match_check_4:  #361 (line in Coconut source)
        getter = _coconut_match_set_name_getter  #361 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #361 (line in Coconut source)
        return [getter,]  #361 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #362 (line in Coconut source)
        if not TYPE_CHECKING:  #362 (line in Coconut source)
            _coconut_case_fact_2 = _coconut.isinstance(_coconut_case_match_to_4, Methods if TYPE_CHECKING or _coconut_type(Methods) is _coconut_type else _coconut_checkable(Methods))  #362 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2:  #362 (line in Coconut source)
            if TYPE_CHECKING:  #362 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #362 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_4, Methods if TYPE_CHECKING or _coconut_type(Methods) is _coconut_type else _coconut_checkable(Methods))):  #362 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_fields(_coconut_case_match_to_4, Methods, 'Methods', 2)  # type: _coconut_matched_fields  #362 (line in Coconut source)
                if _coconut_match_temp_55 is not None:  #362 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_55[1]  #362 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_57, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_57) == 0):  #362 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #362 (line in Coconut source)
            if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)):  #362 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Methods(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #362 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #362 (line in Coconut source)
            return ["handle" + r.resourceName,]  #362 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #363 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2:  #363 (line in Coconut source)
            if TYPE_CHECKING:  #363 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #363 (line in Coconut source)
                _coconut_match_set_name_methods = _coconut.unmatched  #363 (line in Coconut source)
                methods = _coconut.unmatched  #363 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_4, Methods if TYPE_CHECKING or _coconut_type(Methods) is _coconut_type else _coconut_checkable(Methods))):  #363 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_fields(_coconut_case_match_to_4, Methods, 'Methods', 2) if TYPE_CHECKING or _coconut_match_temp_55 is not _coconut_case_match_to_4 else _coconut_case_match_to_4  # type: _coconut_matched_fields  #363 (line in Coconut source)
                if _coconut_match_temp_58 is not None:  #363 (line in Coconut source)
                    _coconut_match_set_name_methods = _coconut_match_temp_58[1]  #363 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #363 (line in Coconut source)
            if _coconut_case_match_check_4:  #363 (line in Coconut source)
                methods = _coconut_match_set_name_methods  #363 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #363 (line in Coconut source)
            return [m.lower() + r.resourceName for m in methods]  #363 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #360 (line in Coconut source)
        if TYPE_CHECKING:  #360 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #360 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Subsite, 2)[0] or Subsite) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Methods, 2)[0] or Methods):  #360 (line in Coconut source)
                _coconut.match_already_handled()  #360 (line in Coconut source)
            else:  #360 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #360 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #360 (line in Coconut source)

    raise _coconut_MatchError('match r.resourceDispatch:', _coconut_case_match_to_4)  #360 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(resourceHandlers)  #358 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def _parse_route(tp: T.Any, path: RoutePieces) -> Maybe[T.Any]:  #366 (line in Coconut source)
    _coconut_case_match_to_5 = matchRoute(tp, path[0])  #367 (line in Coconut source)
    if not TYPE_CHECKING:  #368 (line in Coconut source)
        _coconut_match_temp_59 = _coconut_sentinel  #368 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #368 (line in Coconut source)
    if not TYPE_CHECKING:  #368 (line in Coconut source)
        _coconut_case_fact_3 = _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #368 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_3:  #368 (line in Coconut source)
        if TYPE_CHECKING:  #368 (line in Coconut source)
            _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #368 (line in Coconut source)
            _coconut_match_set_name_route = _coconut.unmatched  #368 (line in Coconut source)
            route = _coconut.unmatched  #368 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #368 (line in Coconut source)
            _coconut_match_temp_59 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #368 (line in Coconut source)
            if _coconut_match_temp_59 is not None:  #368 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_temp_59[0]  #368 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, MatchedRoute):  #368 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is MatchedRoute and _coconut.len(_coconut_match_temp_60) == 3 else _coconut_match_data_fields(_coconut_match_temp_60, MatchedRoute, 'MatchedRoute', 3)  #368 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #368 (line in Coconut source)
                        _coconut_match_set_name_route = _coconut_match_temp_61[2]  #368 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #368 (line in Coconut source)
        if _coconut_case_match_check_5:  #368 (line in Coconut source)
            route = _coconut_match_set_name_route  #368 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #368 (line in Coconut source)
        return _coconut_tail_call_of(Just)(route)  #368 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #369 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_3:  #369 (line in Coconut source)
            if TYPE_CHECKING:  #369 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #369 (line in Coconut source)
                _coconut_match_set_name_sub = _coconut.unmatched  #369 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #369 (line in Coconut source)
                _coconut_match_set_name_toRoute = _coconut.unmatched  #369 (line in Coconut source)
                sub = _coconut.unmatched  #369 (line in Coconut source)
                rest = _coconut.unmatched  #369 (line in Coconut source)
                toRoute = _coconut.unmatched  #369 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #369 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_59 is not _coconut_case_match_to_5 else _coconut_case_match_to_5  # type: _coconut_matched_fields  #369 (line in Coconut source)
                if _coconut_match_temp_62 is not None:  #369 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_62[0]  #369 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_63, MatchedSubsite):  #369 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is MatchedSubsite and _coconut.len(_coconut_match_temp_63) == 5 else _coconut_match_data_fields(_coconut_match_temp_63, MatchedSubsite, 'MatchedSubsite', 5)  #369 (line in Coconut source)
                        if _coconut_match_temp_64 is not None:  #369 (line in Coconut source)
                            _coconut_match_set_name_sub = _coconut_match_temp_64[2]  #369 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_64[3]  #369 (line in Coconut source)
                            _coconut_match_set_name_toRoute = _coconut_match_temp_64[4]  #369 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #369 (line in Coconut source)
            if _coconut_case_match_check_5:  #369 (line in Coconut source)
                sub = _coconut_match_set_name_sub  #369 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #369 (line in Coconut source)
                toRoute = _coconut_match_set_name_toRoute  #369 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #369 (line in Coconut source)
            return _coconut_tail_call_of(parseRoute(sub, (rest, path[1])).__fmap__)(toRoute)  #370 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #371 (line in Coconut source)
        if TYPE_CHECKING:  #371 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #371 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #371 (line in Coconut source)
            _coconut_match_temp_65 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #371 (line in Coconut source)
            if _coconut_match_temp_65 is not None:  #371 (line in Coconut source)
                _coconut_case_match_check_5 = True  #371 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #371 (line in Coconut source)
            return nothing  #371 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #367 (line in Coconut source)
        if TYPE_CHECKING:  #367 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #367 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #367 (line in Coconut source)
                _coconut.match_already_handled()  #367 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #367 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #367 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_5))[0]  #367 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, MatchedRoute) or _coconut.isinstance(_coconut_exhaustiveness_field_0, MatchedSubsite):  #367 (line in Coconut source)
                    _coconut.match_already_handled()  #367 (line in Coconut source)
                else:  #367 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #367 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #367 (line in Coconut source)
            else:  #367 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #367 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #367 (line in Coconut source)

    raise _coconut_MatchError('match matchRoute(tp, path[0]):', _coconut_case_match_to_5)  #367 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_route)  #366 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def _attrs(routes: _Routes, route: T.Any) -> T.AbstractSet[str]:  #374 (line in Coconut source)
    while True:  #374 (line in Coconut source)
        _coconut_case_match_to_6 = routes.entry_of(route)  #375 (line in Coconut source)
        _coconut_case_match_check_6 = False  # type: _coconut.bool  #376 (line in Coconut source)
        if TYPE_CHECKING:  #376 (line in Coconut source)
            _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #376 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #376 (line in Coconut source)
            r = _coconut.unmatched  #376 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, _Entry):  #376 (line in Coconut source)
            _coconut_match_temp_66 = _coconut_case_match_to_6 if _coconut_type(_coconut_case_match_to_6) is _Entry and _coconut.len(_coconut_case_match_to_6) == 3 else _coconut_match_data_fields(_coconut_case_match_to_6, _Entry, '_Entry', 3)  #376 (line in Coconut source)
            if _coconut_match_temp_66 is not None:  #376 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_temp_66[0]  #376 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, ResourceLeaf if TYPE_CHECKING or _coconut_type(ResourceLeaf) is _coconut_type else _coconut_checkable(ResourceLeaf)):  #376 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_67, ResourceLeaf, 'ResourceLeaf', 1)  # type: _coconut_matched_fields  #376 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #376 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_68[0]  #376 (line in Coconut source)
                        _coconut_case_match_check_6 = True  #376 (line in Coconut source)
        if _coconut_case_match_check_6:  #376 (line in Coconut source)
            r = _coconut_match_set_name_r  #376 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #376 (line in Coconut source)
            return frozenset(r.resourceAttrs)  #376 (line in Coconut source)
        if TYPE_CHECKING:  #377 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #377 (line in Coconut source)
        entry = _coconut_case_match_to_6  #377 (line in Coconut source)
        try:  #377 (line in Coconut source)
            _coconut_tre_check_0 = _attrs is _coconut_recursive_func_0  #377 (line in Coconut source)
        except _coconut.NameError:  #377 (line in Coconut source)
            _coconut_tre_check_0 = False  #377 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #377 (line in Coconut source)
            (routes, route,) = (routes.inside(entry), _last(route),)  #377 (line in Coconut source)
            continue  #377 (line in Coconut source)
        else:  #377 (line in Coconut source)
            return _coconut_tail_call_of(_attrs)(routes.inside(entry), _last(route))  #377 (line in Coconut source)
        return None  #374 (line in Coconut source)


_coconut_recursive_func_0 = _attrs  #374 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attrs)  #374 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #380 (line in Coconut source)

def mkYesodData(resources: _coconut.typing.Union[str, _coconut.typing.Sequence[ResourceTree[str]]]) -> _coconut.typing.Callable[[type[_coconut_typevar_A_1]], type[_coconut_typevar_A_1]]:  #380 (line in Coconut source)
    """
    mkYesodData :: String -> [ResourceTree String] -> Q [Dec]
    -- a decorator for a union of routes, given what parseRoutes takes, or what
    --  it returns
    """  #385 (line in Coconut source)
    trees = parseRoutes(resources) if (_coconut.isinstance)(resources, str) else resources  #386 (line in Coconut source)

    def with_routes(tp: type[_coconut_typevar_A_1]) -> type[_coconut_typevar_A_1]:  #388 (line in Coconut source)
        cls: T.Any = tp  #389 (line in Coconut source)
        routes = _Routes(cls, trees)  #390 (line in Coconut source)
        cls.__yesodRoutes__ = routes  # NOQA (a decorator adds methods to its class)  #391 (line in Coconut source)
        cls.__renderRoute__ = lambda route: _render(routes, route)  # NOQA  #392 (line in Coconut source)
        cls.__routeAttrs__ = lambda route: _attrs(routes, route)  # NOQA  #393 (line in Coconut source)
        cls.__parseRoute__ = staticmethod(_coconut_partial(_parse_route, cls))  # NOQA  #394 (line in Coconut source)
        return tp  #395 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_routes, None, lambda: {"type": lambda: type, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #388 (line in Coconut source)


    return with_routes  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkYesodData)  #380 (line in Coconut source)


__all__ = [  #400 (line in Coconut source)
    "handlerNames",  #401 (line in Coconut source)
    "Match",  #402 (line in Coconut source)
    "MatchedRoute",  #403 (line in Coconut source)
    "MatchedSubsite",  #404 (line in Coconut source)
    "matchRoute",  #405 (line in Coconut source)
    "mkYesodData",  #406 (line in Coconut source)
    "parseRoute",  #407 (line in Coconut source)
    "renderRoute",  #408 (line in Coconut source)
    "resourceHandlers",  #409 (line in Coconut source)
    "routeAttrs",  #410 (line in Coconut source)
    "RoutePieces",  #411 (line in Coconut source)
    "routesOf"]  #412 (line in Coconut source)
