#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x26c6db03

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/System/Console/CmdArgs/Explicit/Type.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.CmdArgs.Explicit.Type (from the cmdargs package): what a
command line can have on it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.deriving import Eq  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)

if TYPE_CHECKING:  #12 (line in Coconut source)
    Name = _coconut.TypeAliasType("Name", 'str')  # type: _coconut.typing.TypeAlias  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    Name = _coconut_type_alias('Name', 'str', _coconut.globals())  #12 (line in Coconut source)

if TYPE_CHECKING:  #13 (line in Coconut source)
    Help = _coconut.TypeAliasType("Help", 'str')  # type: _coconut.typing.TypeAlias  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    Help = _coconut_type_alias('Help', 'str', _coconut.globals())  #13 (line in Coconut source)

if TYPE_CHECKING:  #14 (line in Coconut source)
    FlagHelp = _coconut.TypeAliasType("FlagHelp", 'str')  # type: _coconut.typing.TypeAlias  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    FlagHelp = _coconut_type_alias('FlagHelp', 'str', _coconut.globals())  #14 (line in Coconut source)


#: Update a = String -> a -> Either String a -- what a flag or argument does
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    Update = _coconut.TypeAliasType("Update", '_coconut.typing.Callable[[str, _coconut_typevar_A_0], Either[str, _coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    Update = _coconut_type_alias('Update', '_coconut.typing.Callable[[str, _coconut_typevar_A_0], Either[str, _coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #17 (line in Coconut source)



@_coconut_tco  #20 (line in Coconut source)
def parseBool(s: str) -> Maybe[bool]:  #20 (line in Coconut source)
    """
    parseBool :: String -> Maybe Bool
    """  #23 (line in Coconut source)
    _coconut_where_word_0 = s.lower()  #27 (line in Coconut source)


    if _coconut_where_word_0 in ("true", "yes", "on", "enabled", "1"):  #24 (line in Coconut source)
        return _coconut_tail_call_of(Just)(True)  #24 (line in Coconut source)
    if _coconut_where_word_0 in ("false", "no", "off", "disabled", "0"):  #25 (line in Coconut source)
        return _coconut_tail_call_of(Just)(False)  #25 (line in Coconut source)
    return nothing  #25 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBool)  #20 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #53 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Group(_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut_typevar_A_1]', '_coconut.typing.Sequence[_coconut_typevar_A_1]', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[_coconut_typevar_A_1]])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #30 (line in Coconut source)
        __match_args__ = ('groupUnnamed', 'groupHidden', 'groupNamed')  #30 (line in Coconut source)
        def __new__(cls,  #30 (line in Coconut source)
            groupUnnamed: '_coconut.typing.Sequence[_coconut_typevar_A_1]',  #31 (line in Coconut source)
            groupHidden: '_coconut.typing.Sequence[_coconut_typevar_A_1]',  #32 (line in Coconut source)
            groupNamed: '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[_coconut_typevar_A_1]])]'):  #33 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def groupUnnamed(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_1]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def groupHidden(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_1]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def groupNamed(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[_coconut_typevar_A_1]])]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Group(_coconut.NamedTuple("Group", [("groupUnnamed", '_coconut.typing.Sequence[_coconut_typevar_A_1]'), ("groupHidden", '_coconut.typing.Sequence[_coconut_typevar_A_1]'), ("groupNamed", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[_coconut_typevar_A_1]])]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class Group(_coconut_data_fields_Group[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #30 (line in Coconut source)
    """
    data Group a = Group {
        groupUnnamed :: [a] -- normal items
      , groupHidden :: [a]  -- ones that aren't in the help message
      , groupNamed :: [(Help, [a])]
      }
    """  #41 (line in Coconut source)

    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('groupUnnamed', 'groupHidden', 'groupNamed')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        groupUnnamed: _coconut.typing.Sequence[_coconut_typevar_A_1]  #30 (line in Coconut source)
        groupHidden: _coconut.typing.Sequence[_coconut_typevar_A_1]  #30 (line in Coconut source)
        groupNamed: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[_coconut_typevar_A_1]])]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (groupUnnamed, groupHidden, groupNamed,) = _coconut.data_field_getters(3)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    def __new__(cls,  #30 (line in Coconut source)
        groupUnnamed: _coconut.typing.Sequence[_coconut_typevar_A_1]=(),  #31 (line in Coconut source)
        groupHidden: _coconut.typing.Sequence[_coconut_typevar_A_1]=(),  #32 (line in Coconut source)
        groupNamed: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[_coconut_typevar_A_1]])]=()):  #33 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (groupUnnamed, groupHidden, groupNamed))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #30 (line in Coconut source)
        _field_defaults = {"groupUnnamed": __new__.__defaults__[0], "groupHidden": __new__.__defaults__[1], "groupNamed": __new__.__defaults__[2]}  #30 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> Group[_coconut_typevar_B_0]:  #43 (line in Coconut source)
        return Group(  #44 (line in Coconut source)
            [*map(func, self.groupUnnamed),],  #45 (line in Coconut source)
            [*map(func, self.groupHidden),],  #46 (line in Coconut source)
            [(name, [*map(func, xs),]) for name, xs in self.groupNamed])  #47 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    def __mempty__() -> Group[T.Any]:  #51 (line in Coconut source)
        return Group()  #51 (line in Coconut source)


    def __mappend__(self, other: Group[_coconut_typevar_B_1]) -> Group[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_1]]:  #53 (line in Coconut source)
        return Group(  #54 (line in Coconut source)
            [*self.groupUnnamed, *other.groupUnnamed],  #55 (line in Coconut source)
            [*self.groupHidden, *other.groupHidden],  #56 (line in Coconut source)
            [*self.groupNamed, *other.groupNamed])  #57 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('groupUnnamed', 'groupHidden', 'groupNamed'))  #54 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #61 (line in Coconut source)

def fromGroup(group: Group[_coconut_typevar_A_2]) -> _coconut.typing.Sequence[_coconut_typevar_A_2]:  #61 (line in Coconut source)
    """
    fromGroup :: Group a -> [a]
    """  #64 (line in Coconut source)
    return [  #65 (line in Coconut source)
        *group.groupUnnamed,  #66 (line in Coconut source)
        *group.groupHidden,  #67 (line in Coconut source)
        *(x for _, xs in group.groupNamed for x in xs)]  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGroup)  #61 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #72 (line in Coconut source)

def toGroup(xs: _coconut.typing.Sequence[_coconut_typevar_A_3]) -> Group[_coconut_typevar_A_3]:  #72 (line in Coconut source)
    """
    toGroup :: [a] -> Group a
    """  #75 (line in Coconut source)
    return Group(xs)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toGroup)  #72 (line in Coconut source)


@deriving(Eq, Ord)  #79 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('FlagInfo'))  #80 (line in Coconut source)
class _coconut_union_FlagInfo(_coconut.union_base):  #80 (line in Coconut source)
    """
    data FlagInfo
        = FlagReq            -- a required value
        | FlagOpt String     -- an optional one, and what it is if it isn't given
        | FlagOptRare String -- one that needs an = before it
        | FlagNone           -- no value
    """  #87 (line in Coconut source)

    __slots__ = ()  #80 (line in Coconut source)
    if TYPE_CHECKING:  #80 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FlagReq], _coconut.typing.Type[FlagOpt], _coconut.typing.Type[FlagOptRare], _coconut.typing.Type[FlagNone]], ...]]'  #80 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FlagInfo]]'  #80 (line in Coconut source)
    else:  #80 (line in Coconut source)
        _coconut_union_variants = ('FlagReq', 'FlagOpt', 'FlagOptRare', 'FlagNone')  #80 (line in Coconut source)
class FlagReq(_coconut_union_FlagInfo, _coconut.collections.namedtuple("FlagReq", ()), _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ()  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)

class FlagOpt(_coconut_union_FlagInfo, _coconut.NamedTuple("FlagOpt", [("default", 'str')]), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('default',)  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        default: str  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (default,) = _coconut.data_field_getters(1)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('default',))  #90 (line in Coconut source)
class FlagOptRare(_coconut_union_FlagInfo, _coconut.NamedTuple("FlagOptRare", [("default", 'str')]), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('default',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        default: str  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (default,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('default',))  #91 (line in Coconut source)
class FlagNone(_coconut_union_FlagInfo, _coconut.collections.namedtuple("FlagNone", ()), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ()  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)



if TYPE_CHECKING:  #80 (line in Coconut source)
    FlagInfo: _coconut.typing.TypeAlias = FlagReq | FlagOpt | FlagOptRare | FlagNone  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    _coconut_union_FlagInfo.__union_variants__ = (FlagReq, FlagOpt, FlagOptRare, FlagNone)  #80 (line in Coconut source)
    _coconut_union_FlagInfo.__union__ = _coconut_union_FlagInfo  #80 (line in Coconut source)
    FlagInfo = _coconut_union_FlagInfo  #80 (line in Coconut source)

if TYPE_CHECKING:  #95 (line in Coconut source)
    def fromFlagOpt(info: FlagInfo) -> str:  #95 (line in Coconut source)
        """
    fromFlagOpt :: FlagInfo -> String
    """  #95 (line in Coconut source)

        if _coconut.isinstance(info, FlagOpt):  #100 (line in Coconut source)
            _coconut_case_x_0 = info.default  #100 (line in Coconut source)
            return _coconut_case_x_0  #100 (line in Coconut source)
        if _coconut.isinstance(info, FlagOptRare):  #101 (line in Coconut source)
            _coconut_case_x_1 = info.default  #101 (line in Coconut source)
            return _coconut_case_x_1  #101 (line in Coconut source)
        raise ValueError(f"fromFlagOpt: {info}")  #103 (line in Coconut source)


else:  #95 (line in Coconut source)
    @_coconut_match_params('0 info', {"info": 'FlagInfo', "return": 'str'})  #95 (line in Coconut source)
    def fromFlagOpt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)
        """
    fromFlagOpt :: FlagInfo -> String
    """  #95 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #95 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #95 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, FlagOpt):  #100 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, FlagOpt, 'FlagOpt', 1)  #100 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)

                return x  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, FlagOptRare):  #101 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, FlagOptRare, 'FlagOptRare', 1)  #101 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #101 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                x = _coconut_match_set_name_x  #101 (line in Coconut source)

                return x  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("info" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("info")  #102 (line in Coconut source)
                _coconut_match_set_name_info = _coconut_match_temp_4  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                info = _coconut_match_set_name_info  #102 (line in Coconut source)

                raise ValueError(f"fromFlagOpt: {info}")  #103 (line in Coconut source)



        if _coconut_match_check_0 is False:  #95 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromFlagOpt', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #106 (line in Coconut source)
if TYPE_CHECKING:  #106 (line in Coconut source)
    class _coconut_data_fields_Flag(_coconut.typing.Tuple['_coconut.typing.Sequence[str]', 'FlagInfo', 'Update[_coconut_typevar_A_4]', 'str', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #106 (line in Coconut source)
        __match_args__ = ('flagNames', 'flagInfo', 'flagValue', 'flagType', 'flagHelp')  #106 (line in Coconut source)
        def __new__(cls,  #106 (line in Coconut source)
            flagNames: '_coconut.typing.Sequence[str]',  #107 (line in Coconut source)
            flagInfo: 'FlagInfo',  #108 (line in Coconut source)
            flagValue: 'Update[_coconut_typevar_A_4]',  #109 (line in Coconut source)
            flagType: 'str',  #110 (line in Coconut source)
            flagHelp: 'str'):  #111 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #106 (line in Coconut source)
        @_coconut.property  #106 (line in Coconut source)
        def flagNames(self) -> '_coconut.typing.Sequence[str]':  #106 (line in Coconut source)
            raise _coconut.NotImplementedError()  #106 (line in Coconut source)
        @_coconut.property  #106 (line in Coconut source)
        def flagInfo(self) -> 'FlagInfo':  #106 (line in Coconut source)
            raise _coconut.NotImplementedError()  #106 (line in Coconut source)
        @_coconut.property  #106 (line in Coconut source)
        def flagValue(self) -> 'Update[_coconut_typevar_A_4]':  #106 (line in Coconut source)
            raise _coconut.NotImplementedError()  #106 (line in Coconut source)
        @_coconut.property  #106 (line in Coconut source)
        def flagType(self) -> 'str':  #106 (line in Coconut source)
            raise _coconut.NotImplementedError()  #106 (line in Coconut source)
        @_coconut.property  #106 (line in Coconut source)
        def flagHelp(self) -> 'str':  #106 (line in Coconut source)
            raise _coconut.NotImplementedError()  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    class _coconut_data_fields_Flag(_coconut.NamedTuple("Flag", [("flagNames", '_coconut.typing.Sequence[str]'), ("flagInfo", 'FlagInfo'), ("flagValue", 'Update[_coconut_typevar_A_4]'), ("flagType", 'str'), ("flagHelp", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #106 (line in Coconut source)
        __slots__ = ()  #106 (line in Coconut source)
class Flag(_coconut_data_fields_Flag[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_A_4]):  #106 (line in Coconut source)
    """
    data Flag a = Flag {
        flagNames :: [Name]
      , flagInfo :: FlagInfo
      , flagValue :: Update a
      , flagType :: FlagHelp -- what the value is, such as FILE, DIR, or EXT
      , flagHelp :: Help
      }
    """  #121 (line in Coconut source)

    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('flagNames', 'flagInfo', 'flagValue', 'flagType', 'flagHelp')  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        flagNames: _coconut.typing.Sequence[str]  #106 (line in Coconut source)
        flagInfo: FlagInfo  #106 (line in Coconut source)
        flagValue: Update[_coconut_typevar_A_4]  #106 (line in Coconut source)
        flagType: str  #106 (line in Coconut source)
        flagHelp: str  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (flagNames, flagInfo, flagValue, flagType, flagHelp,) = _coconut.data_field_getters(5)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)

    @_coconut_tco  #123 (line in Coconut source)
    def __show__(self) -> str:  #123 (line in Coconut source)
        from prelude.System.Console.CmdArgs.Explicit.Help import helpFlag as _coconut_where_helpFlag_0  #124 (line in Coconut source)


        return _coconut_tail_call_of(_shown)([_coconut_where_helpFlag_0(self),])  #123 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('flagNames', 'flagInfo', 'flagValue', 'flagType', 'flagHelp'))  #124 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #127 (line in Coconut source)
if TYPE_CHECKING:  #127 (line in Coconut source)
    class _coconut_data_fields_Arg(_coconut.typing.Tuple['Update[_coconut_typevar_A_5]', 'str', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #127 (line in Coconut source)
        __match_args__ = ('argValue', 'argType', 'argRequire')  #127 (line in Coconut source)
        def __new__(cls, argValue: 'Update[_coconut_typevar_A_5]', argType: 'str', argRequire: 'bool'):  #127 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #127 (line in Coconut source)
        @_coconut.property  #127 (line in Coconut source)
        def argValue(self) -> 'Update[_coconut_typevar_A_5]':  #127 (line in Coconut source)
            raise _coconut.NotImplementedError()  #127 (line in Coconut source)
        @_coconut.property  #127 (line in Coconut source)
        def argType(self) -> 'str':  #127 (line in Coconut source)
            raise _coconut.NotImplementedError()  #127 (line in Coconut source)
        @_coconut.property  #127 (line in Coconut source)
        def argRequire(self) -> 'bool':  #127 (line in Coconut source)
            raise _coconut.NotImplementedError()  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    class _coconut_data_fields_Arg(_coconut.NamedTuple("Arg", [("argValue", 'Update[_coconut_typevar_A_5]'), ("argType", 'str'), ("argRequire", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #127 (line in Coconut source)
        __slots__ = ()  #127 (line in Coconut source)
class Arg(_coconut_data_fields_Arg[_coconut_typevar_A_5], _coconut.typing.Generic[_coconut_typevar_A_5]):  #127 (line in Coconut source)
    """
    data Arg a = Arg {
        argValue :: Update a
      , argType :: FlagHelp
      , argRequire :: Bool -- if there has to be at least one of these
      }
    """  #134 (line in Coconut source)

    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('argValue', 'argType', 'argRequire')  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        argValue: Update[_coconut_typevar_A_5]  #127 (line in Coconut source)
        argType: str  #127 (line in Coconut source)
        argRequire: bool  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (argValue, argType, argRequire,) = _coconut.data_field_getters(3)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)

    def __show__(self) -> str:  #136 (line in Coconut source)
        return self.argType  #136 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('argValue', 'argType', 'argRequire'))  #136 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #139 (line in Coconut source)
if TYPE_CHECKING:  #139 (line in Coconut source)
    class _coconut_data_fields_Mode(_coconut.typing.Tuple['Group[Mode[_coconut_typevar_A_6]]', '_coconut.typing.Sequence[str]', '_coconut_typevar_A_6', '_coconut.typing.Callable[[_coconut_typevar_A_6], Either[str, _coconut_typevar_A_6]]', '_coconut.typing.Callable[[_coconut_typevar_A_6], Maybe[_coconut.typing.Sequence[str]]]', 'bool', 'str', '_coconut.typing.Sequence[str]', '(_coconut.typing.Tuple[_coconut.typing.Sequence[Arg[_coconut_typevar_A_6]], Maybe[Arg[_coconut_typevar_A_6]]])', 'Group[Flag[_coconut_typevar_A_6]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_6]):  #139 (line in Coconut source)
        __match_args__ = ('modeGroupModes', 'modeNames', 'modeValue', 'modeCheck', 'modeReform', 'modeExpandAt', 'modeHelp', 'modeHelpSuffix', 'modeArgs', 'modeGroupFlags')  #139 (line in Coconut source)
        def __new__(cls,  #139 (line in Coconut source)
            modeGroupModes: 'Group[Mode[_coconut_typevar_A_6]]',  #140 (line in Coconut source)
            modeNames: '_coconut.typing.Sequence[str]',  #141 (line in Coconut source)
            modeValue: '_coconut_typevar_A_6',  #142 (line in Coconut source)
            modeCheck: '_coconut.typing.Callable[[_coconut_typevar_A_6], Either[str, _coconut_typevar_A_6]]',  #143 (line in Coconut source)
            modeReform: '_coconut.typing.Callable[[_coconut_typevar_A_6], Maybe[_coconut.typing.Sequence[str]]]',  #144 (line in Coconut source)
            modeExpandAt: 'bool',  #145 (line in Coconut source)
            modeHelp: 'str',  #146 (line in Coconut source)
            modeHelpSuffix: '_coconut.typing.Sequence[str]',  #147 (line in Coconut source)
            modeArgs: '(_coconut.typing.Tuple[_coconut.typing.Sequence[Arg[_coconut_typevar_A_6]], Maybe[Arg[_coconut_typevar_A_6]]])',  #148 (line in Coconut source)
            modeGroupFlags: 'Group[Flag[_coconut_typevar_A_6]]'):  #149 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #139 (line in Coconut source)
        @_coconut.property  #139 (line in Coconut source)
        def modeGroupModes(self) -> 'Group[Mode[_coconut_typevar_A_6]]':  #139 (line in Coconut source)
            raise _coconut.NotImplementedError()  #139 (line in Coconut source)
        @_coconut.property  #139 (line in Coconut source)
        def modeNames(self) -> '_coconut.typing.Sequence[str]':  #139 (line in Coconut source)
            raise _coconut.NotImplementedError()  #139 (line in Coconut source)
        @_coconut.property  #139 (line in Coconut source)
        def modeValue(self) -> '_coconut_typevar_A_6':  #139 (line in Coconut source)
            raise _coconut.NotImplementedError()  #139 (line in Coconut source)
        @_coconut.property  #139 (line in Coconut source)
        def modeCheck(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_6], Either[str, _coconut_typevar_A_6]]':  #139 (line in Coconut source)
            raise _coconut.NotImplementedError()  #139 (line in Coconut source)
        @_coconut.property  #139 (line in Coconut source)
        def modeReform(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_6], Maybe[_coconut.typing.Sequence[str]]]':  #139 (line in Coconut source)
            raise _coconut.NotImplementedError()  #139 (line in Coconut source)
        @_coconut.property  #139 (line in Coconut source)
        def modeExpandAt(self) -> 'bool':  #139 (line in Coconut source)
            raise _coconut.NotImplementedError()  #139 (line in Coconut source)
        @_coconut.property  #139 (line in Coconut source)
        def modeHelp(self) -> 'str':  #139 (line in Coconut source)
            raise _coconut.NotImplementedError()  #139 (line in Coconut source)
        @_coconut.property  #139 (line in Coconut source)
        def modeHelpSuffix(self) -> '_coconut.typing.Sequence[str]':  #139 (line in Coconut source)
            raise _coconut.NotImplementedError()  #139 (line in Coconut source)
        @_coconut.property  #139 (line in Coconut source)
        def modeArgs(self) -> '(_coconut.typing.Tuple[_coconut.typing.Sequence[Arg[_coconut_typevar_A_6]], Maybe[Arg[_coconut_typevar_A_6]]])':  #139 (line in Coconut source)
            raise _coconut.NotImplementedError()  #139 (line in Coconut source)
        @_coconut.property  #139 (line in Coconut source)
        def modeGroupFlags(self) -> 'Group[Flag[_coconut_typevar_A_6]]':  #139 (line in Coconut source)
            raise _coconut.NotImplementedError()  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    class _coconut_data_fields_Mode(_coconut.NamedTuple("Mode", [("modeGroupModes", 'Group[Mode[_coconut_typevar_A_6]]'), ("modeNames", '_coconut.typing.Sequence[str]'), ("modeValue", '_coconut_typevar_A_6'), ("modeCheck", '_coconut.typing.Callable[[_coconut_typevar_A_6], Either[str, _coconut_typevar_A_6]]'), ("modeReform", '_coconut.typing.Callable[[_coconut_typevar_A_6], Maybe[_coconut.typing.Sequence[str]]]'), ("modeExpandAt", 'bool'), ("modeHelp", 'str'), ("modeHelpSuffix", '_coconut.typing.Sequence[str]'), ("modeArgs", '(_coconut.typing.Tuple[_coconut.typing.Sequence[Arg[_coconut_typevar_A_6]], Maybe[Arg[_coconut_typevar_A_6]]])'), ("modeGroupFlags", 'Group[Flag[_coconut_typevar_A_6]]')]), _coconut.typing.Generic[_coconut_typevar_A_6]):  #139 (line in Coconut source)
        __slots__ = ()  #139 (line in Coconut source)
class Mode(_coconut_data_fields_Mode[_coconut_typevar_A_6], _coconut.typing.Generic[_coconut_typevar_A_6]):  #139 (line in Coconut source)
    """
    data Mode a = Mode {
        modeGroupModes :: Group (Mode a)    -- the modes inside this one
      , modeNames :: [Name]                 -- the program's name, for the outermost one
      , modeValue :: a                      -- the value to start with
      , modeCheck :: a -> Either String a   -- checks it once there are no more flags
      , modeReform :: a -> Maybe [String]   -- a value's arguments, if they can be found
      , modeExpandAt :: Bool                -- if @file has a file's arguments
      , modeHelp :: Help
      , modeHelpSuffix :: [String]          -- more help, after the flags
      , modeArgs :: ([Arg a], Maybe (Arg a)) -- arguments with no names, and one for any more
      , modeGroupFlags :: Group (Flag a)
      }
    """  #164 (line in Coconut source)

    __slots__ = ()  #139 (line in Coconut source)
    _coconut_is_data = True  #139 (line in Coconut source)
    __match_args__ = ('modeGroupModes', 'modeNames', 'modeValue', 'modeCheck', 'modeReform', 'modeExpandAt', 'modeHelp', 'modeHelpSuffix', 'modeArgs', 'modeGroupFlags')  #139 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #139 (line in Coconut source)
    def __eq__(self, other):  #139 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #139 (line in Coconut source)
    def __hash__(self):  #139 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #139 (line in Coconut source)
    if not TYPE_CHECKING:  #139 (line in Coconut source)
        modeGroupModes: Group[Mode[_coconut_typevar_A_6]]  #139 (line in Coconut source)
        modeNames: _coconut.typing.Sequence[str]  #139 (line in Coconut source)
        modeValue: _coconut_typevar_A_6  #139 (line in Coconut source)
        modeCheck: _coconut.typing.Callable[[_coconut_typevar_A_6], Either[str, _coconut_typevar_A_6]]  #139 (line in Coconut source)
        modeReform: _coconut.typing.Callable[[_coconut_typevar_A_6], Maybe[_coconut.typing.Sequence[str]]]  #139 (line in Coconut source)
        modeExpandAt: bool  #139 (line in Coconut source)
        modeHelp: str  #139 (line in Coconut source)
        modeHelpSuffix: _coconut.typing.Sequence[str]  #139 (line in Coconut source)
        modeArgs: (_coconut.typing.Tuple[_coconut.typing.Sequence[Arg[_coconut_typevar_A_6]], Maybe[Arg[_coconut_typevar_A_6]]])  #139 (line in Coconut source)
        modeGroupFlags: Group[Flag[_coconut_typevar_A_6]]  #139 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #139 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #139 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #139 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #139 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #139 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #139 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (modeGroupModes, modeNames, modeValue, modeCheck, modeReform, modeExpandAt, modeHelp, modeHelpSuffix, modeArgs, modeGroupFlags,) = _coconut.data_field_getters(10)  #139 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #139 (line in Coconut source)

    @_coconut_tco  #166 (line in Coconut source)
    def __show__(self) -> str:  #166 (line in Coconut source)
        from prelude.System.Console.CmdArgs.Explicit.Help import helpTextDefault as _coconut_where_helpTextDefault_0  #167 (line in Coconut source)


        return _coconut_tail_call_of(_shown)(_coconut_where_helpTextDefault_0(self))  #166 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('modeGroupModes', 'modeNames', 'modeValue', 'modeCheck', 'modeReform', 'modeExpandAt', 'modeHelp', 'modeHelpSuffix', 'modeArgs', 'modeGroupFlags'))  #167 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def _shown(text: T.Any) -> str:  #170 (line in Coconut source)
    from prelude.System.Console.CmdArgs.Text import defaultWrap  #171 (line in Coconut source)
    from prelude.System.Console.CmdArgs.Text import showText  #171 (line in Coconut source)
    return _coconut_tail_call_of(showText)(defaultWrap, text)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #170 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def modeModes(mode: Mode[_coconut_typevar_A_7]) -> _coconut.typing.Sequence[Mode[_coconut_typevar_A_7]]:  #175 (line in Coconut source)
    """
    modeModes :: Mode a -> [Mode a]
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(fromGroup)(mode.modeGroupModes)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modeModes)  #175 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #182 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def modeFlags(mode: Mode[_coconut_typevar_A_8]) -> _coconut.typing.Sequence[Flag[_coconut_typevar_A_8]]:  #182 (line in Coconut source)
    """
    modeFlags :: Mode a -> [Flag a]
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(fromGroup)(mode.modeGroupFlags)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modeFlags)  #182 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def checkMode(mode: Mode[T.Any]) -> Maybe[str]:  #189 (line in Coconut source)
    """
    checkMode :: Mode a -> Maybe String
    -- what's wrong with a mode, such as two flags with the same name
    """  #193 (line in Coconut source)
    _coconut_where_modes_0 = modeModes(mode)  #203 (line in Coconut source)


    return _coconut_tail_call_of(((lambda problems: Just(problems[0]) if problems else nothing)))((  #194 (line in Coconut source)
        *_name_problems("modes", [name for m in _coconut_where_modes_0 for name in m.modeNames]),  #195 (line in Coconut source)
        *(problem for m in _coconut_where_modes_0 for problem in checkMode(m)),  #196 (line in Coconut source)
        *_group_problems(mode.modeGroupModes),  #197 (line in Coconut source)
        *_group_problems(mode.modeGroupFlags),  #198 (line in Coconut source)
        *_name_problems(  #199 (line in Coconut source)
            "flag names", [name for f in modeFlags(mode) for name in f.flagNames])))  #200 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkMode)  #189 (line in Coconut source)


def _group_problems(group: Group[T.Any]) -> _coconut.typing.Sequence[str]:  #206 (line in Coconut source)
    return [*(  #207 (line in Coconut source)
            ["Empty group name",]  #209 (line in Coconut source)
            if any((name == "" for name, _ in group.groupNamed))  #210 (line in Coconut source)
            else []),  #211 (line in Coconut source)
        *(["Empty group contents",] if any((not xs for _, xs in group.groupNamed)) else [])]  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group_problems)  #206 (line in Coconut source)


def _name_problems(what: str, names: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #217 (line in Coconut source)
    from prelude.base.show import show as _coconut_where_quoted_0  #225 (line in Coconut source)
    _coconut_where_repeated_0 = [name for i, name in enumerate(names) if name in names[:i]]  #226 (line in Coconut source)


    return [  #218 (line in Coconut source)
        *(["Empty names",] if "" in names else []), *(  #219 (line in Coconut source)
            f"Sanity check failed, multiple {what}: {' '.join([_coconut_where_quoted_0(n) for n in names if n == name])}"  #221 (line in Coconut source)
            for name in _coconut_where_repeated_0[:1])]  #222 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_problems)  #217 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #229 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def remap(  #229 (line in Coconut source)
    embed: _coconut.typing.Callable[[_coconut_typevar_A_9], _coconut_typevar_B_2],  #230 (line in Coconut source)
    extract: _coconut.typing.Callable[[_coconut_typevar_B_2], (_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut.typing.Callable[[_coconut_typevar_A_9], _coconut_typevar_B_2]])],  #231 (line in Coconut source)
    x: T.Any  #232 (line in Coconut source)
    ) -> T.Any:  #233 (line in Coconut source)
    """
    remap :: Remap m => (a -> b) -> (b -> (a, a -> b)) -> m a -> m b
    -- changes the type of a Mode, Flag, or Arg's value, given how to embed one,
    --  and how to get it out and put another in
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(_remap)(x, embed, extract)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(remap)  #229 (line in Coconut source)


if TYPE_CHECKING:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    def _remap(x: _coconut.typing.Union[Mode[T.Any], Flag[T.Any], Arg[T.Any]], embed: T.Any, extract: T.Any) -> T.Any:  #242 (line in Coconut source)

        if _coconut.isinstance(x, Mode):  #248 (line in Coconut source)
            mode = x  #248 (line in Coconut source)
            _coconut_where_again_0 = _coconut_complex_partial(_remap, {1: embed, 2: extract}, 3, ())  #257 (line in Coconut source)
            _coconut_where_first_0, _coconut_where_rest_0 = mode.modeArgs  #258 (line in Coconut source)
            return mode._replace(  #249 (line in Coconut source)
                modeGroupModes=mode.modeGroupModes.__fmap__(_coconut_where_again_0),  #250 (line in Coconut source)
                modeValue=embed(mode.modeValue),  #251 (line in Coconut source)
                modeCheck=_coconut_partial(_remap_update(extract, lambda _, value: mode.modeCheck(value)), ""),  #252 (line in Coconut source)
                modeReform=lambda value: mode.modeReform(extract(value)[0]),  #253 (line in Coconut source)
                modeArgs=([*map(_coconut_where_again_0, _coconut_where_first_0),], fmap(_coconut_where_again_0, _coconut_where_rest_0)),  #254 (line in Coconut source)
                modeGroupFlags=mode.modeGroupFlags.__fmap__(_coconut_where_again_0))  #255 (line in Coconut source)

        if _coconut.isinstance(x, Flag):  #259 (line in Coconut source)
            flag = x  #259 (line in Coconut source)
            return flag._replace(flagValue=_remap_update(extract, flag.flagValue))  #260 (line in Coconut source)
        if _coconut.isinstance(x, Arg):  #261 (line in Coconut source)
            arg = x  #261 (line in Coconut source)
            return arg._replace(argValue=_remap_update(extract, arg.argValue))  #262 (line in Coconut source)


        raise _coconut.NotImplementedError  #242 (line in Coconut source)
else:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    @_coconut_match_params('1 x, embed, extract', {"x": '_coconut.typing.Union[Mode[T.Any], Flag[T.Any], Arg[T.Any]]', "embed": 'T.Any', "extract": 'T.Any', "return": 'T.Any'})  #242 (line in Coconut source)
    def _remap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #242 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #242 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #242 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #242 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #242 (line in Coconut source)
        if not _coconut_match_check_1:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #248 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("mode" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("embed" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("extract" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("mode")  #248 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("embed")  #248 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("extract")  #248 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_5, Mode):  #248 (line in Coconut source)
                    _coconut_match_set_name_mode = _coconut_match_temp_5  #248 (line in Coconut source)
                    _coconut_match_set_name_embed = _coconut_match_temp_6  #248 (line in Coconut source)
                    _coconut_match_set_name_extract = _coconut_match_temp_7  #248 (line in Coconut source)
                    if not _coconut_match_kwargs:  #248 (line in Coconut source)
                        _coconut_match_check_1 = True  #248 (line in Coconut source)
            if _coconut_match_check_1:  #248 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #248 (line in Coconut source)
                embed = _coconut_match_set_name_embed  #248 (line in Coconut source)
                extract = _coconut_match_set_name_extract  #248 (line in Coconut source)

                _coconut_where_again_0 = _coconut_complex_partial(_remap, {1: embed, 2: extract}, 3, ())  #257 (line in Coconut source)
                _coconut_where_first_0, _coconut_where_rest_0 = mode.modeArgs  #258 (line in Coconut source)
                return _coconut_tail_call_of(mode._replace)(  #249 (line in Coconut source)
                    modeGroupModes=mode.modeGroupModes.__fmap__(_coconut_where_again_0),  #250 (line in Coconut source)
                    modeValue=embed(mode.modeValue),  #251 (line in Coconut source)
                    modeCheck=_coconut_partial(_remap_update(extract, lambda _, value: mode.modeCheck(value)), ""),  #252 (line in Coconut source)
                    modeReform=lambda value: mode.modeReform(extract(value)[0]),  #253 (line in Coconut source)
                    modeArgs=([*map(_coconut_where_again_0, _coconut_where_first_0),], fmap(_coconut_where_again_0, _coconut_where_rest_0)),  #254 (line in Coconut source)
                    modeGroupFlags=mode.modeGroupFlags.__fmap__(_coconut_where_again_0))  #255 (line in Coconut source)


        if not _coconut_match_check_1:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #259 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("flag" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("extract" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], Flag):  #259 (line in Coconut source)
                    _coconut_match_set_name_flag = _coconut_match_args[0]  #259 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("extract")  #259 (line in Coconut source)
                    _coconut_match_set_name_extract = _coconut_match_temp_8  #259 (line in Coconut source)
                    if not _coconut_match_kwargs:  #259 (line in Coconut source)
                        _coconut_match_check_1 = True  #259 (line in Coconut source)
            if _coconut_match_check_1:  #259 (line in Coconut source)
                flag = _coconut_match_set_name_flag  #259 (line in Coconut source)
                extract = _coconut_match_set_name_extract  #259 (line in Coconut source)

                return _coconut_tail_call_of(flag._replace)(flagValue=_remap_update(extract, flag.flagValue))  #260 (line in Coconut source)

        if not _coconut_match_check_1:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("arg" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("extract" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], Arg):  #261 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_args[0]  #261 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("extract")  #261 (line in Coconut source)
                    _coconut_match_set_name_extract = _coconut_match_temp_9  #261 (line in Coconut source)
                    if not _coconut_match_kwargs:  #261 (line in Coconut source)
                        _coconut_match_check_1 = True  #261 (line in Coconut source)
            if _coconut_match_check_1:  #261 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #261 (line in Coconut source)
                extract = _coconut_match_set_name_extract  #261 (line in Coconut source)

                return _coconut_tail_call_of(arg._replace)(argValue=_remap_update(extract, arg.argValue))  #262 (line in Coconut source)



        if _coconut_match_check_1 is False:  #242 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _remap', _coconut_match_args, _coconut_match_kwargs)  #242 (line in Coconut source)




def _remap_update(extract: T.Any, update: T.Any) -> T.Any:  #265 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def updated(s: str, value: T.Any) -> T.Any:  #266 (line in Coconut source)
        inner, back = extract(value)  #267 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(back, update(s, inner))  #268 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(updated, None, lambda: {"str": lambda: str, "T": lambda: T})  #266 (line in Coconut source)


    return updated  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remap_update)  #265 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #273 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #273 (line in Coconut source)

@_coconut_tco  #276 (line in Coconut source)
def remap2(embed: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_B_3], extract: _coconut.typing.Callable[[_coconut_typevar_B_3], _coconut_typevar_A_10], x: T.Any) -> T.Any:  #273 (line in Coconut source)
    """
    remap2 :: Remap m => (a -> b) -> (b -> a) -> m a -> m b
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(remap)(embed, lambda value: (extract(value), embed), x)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(remap2)  #273 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #280 (line in Coconut source)

def modeEmpty(value: _coconut_typevar_A_11) -> Mode[_coconut_typevar_A_11]:  #280 (line in Coconut source)
    """
    modeEmpty :: a -> Mode a
    -- a mode with nothing in it, to change with _replace
    """  #284 (line in Coconut source)
    return Mode(Group(), [], value, Right, lambda _: nothing, True, "", [], ([], nothing), Group())  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modeEmpty)  #280 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #288 (line in Coconut source)

@_coconut_tco  #292 (line in Coconut source)
def mode(name: str, value: _coconut_typevar_A_12, help_: str, arg: Arg[_coconut_typevar_A_12], flags: _coconut.typing.Sequence[Flag[_coconut_typevar_A_12]]) -> Mode[_coconut_typevar_A_12]:  #288 (line in Coconut source)
    """
    mode :: Name -> a -> Help -> Arg a -> [Flag a] -> Mode a
    -- a program with flags, and any number of other arguments
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(modeEmpty(value)._replace)(  #293 (line in Coconut source)
        modeNames=[name,],  #294 (line in Coconut source)
        modeHelp=help_,  #295 (line in Coconut source)
        modeArgs=([], Just(arg)),  #296 (line in Coconut source)
        modeGroupFlags=toGroup(flags))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mode)  #288 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #301 (line in Coconut source)

@_coconut_tco  #305 (line in Coconut source)
def modes(name: str, value: _coconut_typevar_A_13, help_: str, inside: _coconut.typing.Sequence[Mode[_coconut_typevar_A_13]]) -> Mode[_coconut_typevar_A_13]:  #301 (line in Coconut source)
    """
    modes :: String -> a -> Help -> [Mode a] -> Mode a
    -- a program with commands
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(modeEmpty(value)._replace)(  #306 (line in Coconut source)
        modeNames=[name,], modeHelp=help_, modeGroupModes=toGroup(inside))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modes)  #301 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #311 (line in Coconut source)

def flagNone(names: _coconut.typing.Sequence[str], func: _coconut.typing.Callable[[_coconut_typevar_A_14], _coconut_typevar_A_14], help_: str) -> Flag[_coconut_typevar_A_14]:  #311 (line in Coconut source)
    """
    flagNone :: [Name] -> (a -> a) -> Help -> Flag a
    -- a flag with no value
    """  #315 (line in Coconut source)
    return Flag(names, FlagNone(), lambda _, x: Right(func(x)), "", help_)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagNone)  #311 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #319 (line in Coconut source)

def flagOpt(  #319 (line in Coconut source)
    default: str,  #320 (line in Coconut source)
    names: _coconut.typing.Sequence[str],  #321 (line in Coconut source)
    update: Update[_coconut_typevar_A_15],  #322 (line in Coconut source)
    kind: str,  #323 (line in Coconut source)
    help_: str  #324 (line in Coconut source)
    ) -> Flag[_coconut_typevar_A_15]:  #325 (line in Coconut source)
    """
    flagOpt :: String -> [Name] -> Update a -> FlagHelp -> Help -> Flag a
    -- a flag whose value is optional
    """  #329 (line in Coconut source)
    return Flag(names, FlagOpt(default), update, kind, help_)  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagOpt)  #319 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #333 (line in Coconut source)

def flagReq(names: _coconut.typing.Sequence[str], update: Update[_coconut_typevar_A_16], kind: str, help_: str) -> Flag[_coconut_typevar_A_16]:  #333 (line in Coconut source)
    """
    flagReq :: [Name] -> Update a -> FlagHelp -> Help -> Flag a
    -- a flag that has to have a value
    """  #337 (line in Coconut source)
    return Flag(names, FlagReq(), update, kind, help_)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagReq)  #333 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #341 (line in Coconut source)

def flagArg(update: Update[_coconut_typevar_A_17], kind: str) -> Arg[_coconut_typevar_A_17]:  #341 (line in Coconut source)
    """
    flagArg :: Update a -> FlagHelp -> Arg a
    """  #344 (line in Coconut source)
    return Arg(update, kind, False)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagArg)  #341 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #348 (line in Coconut source)

def flagBool(names: _coconut.typing.Sequence[str], func: _coconut.typing.Callable[[bool, _coconut_typevar_A_18], _coconut_typevar_A_18], help_: str) -> Flag[_coconut_typevar_A_18]:  #348 (line in Coconut source)
    """
    flagBool :: [Name] -> (Bool -> a -> a) -> Help -> Flag a
    -- a flag that's turned on by itself, or off with =false
    """  #352 (line in Coconut source)
    @_coconut_tco  #353 (line in Coconut source)
    def _coconut_where_update_0(s: str, x: _coconut_typevar_A_18) -> Either[str, _coconut_typevar_A_18]:  #354 (line in Coconut source)
        _coconut_case_match_to_0 = Just(True) if s == "" else parseBool(s)  #355 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #356 (line in Coconut source)
        if TYPE_CHECKING:  #356 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #356 (line in Coconut source)
            _coconut_match_set_name_on = _coconut.unmatched  #356 (line in Coconut source)
            on = _coconut.unmatched  #356 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #356 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #356 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #356 (line in Coconut source)
                _coconut_match_set_name_on = _coconut_match_temp_10[0]  #356 (line in Coconut source)
                _coconut_case_match_check_0 = True  #356 (line in Coconut source)
        if _coconut_case_match_check_0:  #356 (line in Coconut source)
            on = _coconut_match_set_name_on  #356 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #356 (line in Coconut source)
            return _coconut_tail_call_of(Right)(func(on, x))  #357 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #358 (line in Coconut source)
            if TYPE_CHECKING:  #358 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #358 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #358 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #358 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #358 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #358 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #358 (line in Coconut source)
                return _coconut_tail_call_of(Left)("expected boolean value (true/false)")  #359 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #355 (line in Coconut source)
            if TYPE_CHECKING:  #355 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #355 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #355 (line in Coconut source)
                    _coconut.match_already_handled()  #355 (line in Coconut source)
                else:  #355 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #355 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #355 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_update_0, None, lambda: {"str": lambda: str, "_coconut_typevar_A_18": lambda: _coconut_typevar_A_18, "Either": lambda: Either})  #354 (line in Coconut source)


    return Flag(names, FlagOptRare(""), _coconut_where_update_0, "", help_)  #353 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagBool)  #348 (line in Coconut source)


__all__ = [  #362 (line in Coconut source)
    "Name",  #363 (line in Coconut source)
    "Help",  #364 (line in Coconut source)
    "FlagHelp",  #365 (line in Coconut source)
    "Update",  #366 (line in Coconut source)
    "parseBool",  #367 (line in Coconut source)
    "Group",  #368 (line in Coconut source)
    "fromGroup",  #369 (line in Coconut source)
    "toGroup",  #370 (line in Coconut source)
    "FlagInfo",  #371 (line in Coconut source)
    "FlagReq",  #372 (line in Coconut source)
    "FlagOpt",  #373 (line in Coconut source)
    "FlagOptRare",  #374 (line in Coconut source)
    "FlagNone",  #375 (line in Coconut source)
    "fromFlagOpt",  #376 (line in Coconut source)
    "Flag",  #377 (line in Coconut source)
    "Arg",  #378 (line in Coconut source)
    "Mode",  #379 (line in Coconut source)
    "modeModes",  #380 (line in Coconut source)
    "modeFlags",  #381 (line in Coconut source)
    "checkMode",  #382 (line in Coconut source)
    "remap",  #383 (line in Coconut source)
    "remap2",  #384 (line in Coconut source)
    "modeEmpty",  #385 (line in Coconut source)
    "mode",  #386 (line in Coconut source)
    "modes",  #387 (line in Coconut source)
    "flagNone",  #388 (line in Coconut source)
    "flagOpt",  #389 (line in Coconut source)
    "flagReq",  #390 (line in Coconut source)
    "flagArg",  #391 (line in Coconut source)
    "flagBool"]  #392 (line in Coconut source)
