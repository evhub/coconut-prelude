#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5f654029

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Toml/Type/TOML.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Type.TOML (the tomland package): a TOML document, or a table in one.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Toml.Type.Key import Key  #8 (line in Coconut source)
from prelude.Toml.Type.Key import key  #8 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import Leaf  #9 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import PrefixMap  #9 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import differenceWith  #9 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import insert  #9 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import toList  #9 (line in Coconut source)
from prelude.Toml.Type.Value import AnyValue  #10 (line in Coconut source)
from prelude.Toml.Type.Value import Value  #10 (line in Coconut source)


class TOML(_coconut.NamedTuple("TOML", [("tomlPairs", 'T.Mapping[Key, AnyValue]'), ("tomlTables", 'PrefixMap[T.Any]'), ("tomlTableArrays", 'T.Mapping[Key, T.Tuple[T.Any, ...]]')])):  #13 (line in Coconut source)
    """
    data TOML = TOML
        { tomlPairs :: HashMap Key AnyValue
        , tomlTables :: PrefixMap TOML
        , tomlTableArrays :: HashMap Key (NonEmpty TOML)
        }
    -- mappend prefers the first one's values, and joins their tables
    """  #25 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('tomlPairs', 'tomlTables', 'tomlTableArrays')  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        tomlPairs: T.Mapping[Key, AnyValue]  #13 (line in Coconut source)
        tomlTables: PrefixMap[T.Any]  #13 (line in Coconut source)
        tomlTableArrays: T.Mapping[Key, T.Tuple[T.Any, ...]]  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tomlPairs, tomlTables, tomlTableArrays,) = _coconut.data_field_getters(3)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)
    def __new__(cls,  #13 (line in Coconut source)
        tomlPairs: T.Mapping[Key, AnyValue]=frozendict(),  #14 (line in Coconut source)
        tomlTables: PrefixMap[T.Any]=frozendict(),  #15 (line in Coconut source)
        tomlTableArrays: T.Mapping[Key, T.Tuple[T.Any, ...]]=frozendict()):  #16 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tomlPairs, tomlTables, tomlTableArrays))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #13 (line in Coconut source)
        _field_defaults = {"tomlPairs": __new__.__defaults__[0], "tomlTables": __new__.__defaults__[1], "tomlTableArrays": __new__.__defaults__[2]}  #13 (line in Coconut source)

    @staticmethod  #26 (line in Coconut source)
    def __mempty__() -> TOML:  #27 (line in Coconut source)
        return TOML()  #27 (line in Coconut source)


    def __mappend__(self, other: TOML) -> TOML:  #29 (line in Coconut source)
        return TOML(  #29 (line in Coconut source)
            frozendict({**other.tomlPairs, **self.tomlPairs}),  #30 (line in Coconut source)
            frozendict({  #31 (line in Coconut source)
                piece: trees[0] if len(trees) == 1 else trees[0].__mappend__(trees[1])  #32 (line in Coconut source)
                for piece in {**self.tomlTables, **other.tomlTables}  #33 (line in Coconut source)
                for trees in (  #34 (line in Coconut source)
                    [m[piece] for m in (self.tomlTables, other.tomlTables) if piece in m],)}),  #35 (line in Coconut source)
            frozendict({**other.tomlTableArrays, **self.tomlTableArrays}))  #38 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tomlPairs', 'tomlTables', 'tomlTableArrays'))  #29 (line in Coconut source)

@_coconut_tco  #42 (line in Coconut source)
def insertKeyVal(name: _coconut.typing.Union[str, Key], v: AnyValue, toml: TOML) -> TOML:  #42 (line in Coconut source)
    """
    insertKeyVal :: Key -> Value a -> TOML -> TOML
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of((toml)._replace)(tomlPairs=frozendict({**toml.tomlPairs, key(name): v}))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertKeyVal)  #42 (line in Coconut source)


insertKeyAnyVal = insertKeyVal  #49 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def insertTable(name: _coconut.typing.Union[str, Key], table: TOML, toml: TOML) -> TOML:  #52 (line in Coconut source)
    """
    insertTable :: Key -> TOML -> TOML -> TOML
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of((toml)._replace)(tomlTables=insert(key(name), table, toml.tomlTables))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertTable)  #52 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def insertTableArrays(name: _coconut.typing.Union[str, Key], tables: _coconut.typing.Iterable[TOML], toml: TOML) -> TOML:  #59 (line in Coconut source)
    """
    insertTableArrays :: Key -> NonEmpty TOML -> TOML -> TOML
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of((toml)._replace)(  #63 (line in Coconut source)
        tomlTableArrays=frozendict({**toml.tomlTableArrays, key(name): tuple(tables)}))  #64 (line in Coconut source)


#: Something in a table: its name, and a Value, a TOML, or a tuple of them.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertTableArrays)  #59 (line in Coconut source)


if TYPE_CHECKING:  #69 (line in Coconut source)
    Part = _coconut.TypeAliasType("Part", '(_coconut.typing.Tuple[T.Tuple[str, ...], T.Any])')  # type: _coconut.typing.TypeAlias  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    Part = _coconut_type_alias('Part', '(_coconut.typing.Tuple[T.Tuple[str, ...], T.Any])', _coconut.globals())  #69 (line in Coconut source)



def parts(toml: TOML) -> _coconut.typing.Iterable[Part]:  #72 (line in Coconut source)
    return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((k.unKey, v) for k, v in toml.tomlPairs.items()),  #73 (line in Coconut source)
        lambda: ((k.unKey, table) for k, table in toList(toml.tomlTables)),  #74 (line in Coconut source)
        lambda: ((k.unKey, tables) for k, tables in toml.tomlTableArrays.items())))))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parts)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def byFirstPiece(ps: _coconut.typing.Iterable[Part]) -> T.Mapping[str, T.List[Part]]:  #79 (line in Coconut source)
    """
    What there is at the first piece of each name, with the rest of its name.
    A part without a name is a table, whose own parts are what's here.
    """  #83 (line in Coconut source)
    if TYPE_CHECKING:  #84 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(pieces[0]) for [pieces, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #85 (line in Coconut source)
    else:  #84 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #84 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_match_set_name_pieces = _coconut_sentinel  #84 (line in Coconut source)
                pieces = _coconut_sentinel  #84 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #84 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((pieces, _))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #84 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #84 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((pieces, _))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
            _coconut_match_set_name_pieces = _coconut_match_temp_0[0]  #84 (line in Coconut source)
            if _coconut_match_kwargs:  #84 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((pieces, _))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
            pieces = _coconut_match_set_name_pieces  #84 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #84 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((pieces, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)
            return pieces[0]  #85 (line in Coconut source)

    if TYPE_CHECKING:  #84 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((pieces[1:], x)) for [pieces, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #85 (line in Coconut source)
    else:  #84 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #84 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_match_set_name_pieces = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #84 (line in Coconut source)
                pieces = _coconut_sentinel  #84 (line in Coconut source)
                x = _coconut_sentinel  #84 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #84 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((pieces, x))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #84 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #84 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((pieces, x))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
            _coconut_match_set_name_pieces = _coconut_match_temp_1[0]  #84 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[1]  #84 (line in Coconut source)
            if _coconut_match_kwargs:  #84 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((pieces, x))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
            pieces = _coconut_match_set_name_pieces  #84 (line in Coconut source)
            x = _coconut_match_set_name_x  #84 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #84 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((pieces, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)
            return (pieces[1:], x)  #85 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_complex_partial(collectby, {0:  #84 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(pieces[0]) for [pieces, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), 2: (((lambda _coconut_lambda_arg_0: ([((pieces[1:], x)) for [pieces, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))}, 3, ())))(  #85 (line in Coconut source)
        flatten(([(pieces, x),] if pieces else parts(x) for pieces, x in ps)))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byFirstPiece)  #79 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def nested(toml: TOML) -> TOML:  #89 (line in Coconut source)
    """
    The same document, whose names have one piece each: a.b = 1 is b = 1 in
    the table a. (tomland's codecs tell those apart, but it means the same.)
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(_nested)(parts(toml))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nested)  #89 (line in Coconut source)


def _nested(ps: _coconut.typing.Iterable[Part]) -> TOML:  #97 (line in Coconut source)
    _coconut_where_groups_0 = byFirstPiece(ps)  #115 (line in Coconut source)
    _coconut_where_leaves_0 = {  #116 (line in Coconut source)
        piece: x  #117 (line in Coconut source)
        for piece, xs in _coconut_where_groups_0.items()  #118 (line in Coconut source)
        for pieces, x in xs  #119 (line in Coconut source)
        if not pieces and not (isinstance)(x, TOML)}  #120 (line in Coconut source)


    return TOML(  #98 (line in Coconut source)
        frozendict(  #99 (line in Coconut source)
            {Key((piece,)): x for piece, x in _coconut_where_leaves_0.items() if (isinstance)(x, Value)}),  #100 (line in Coconut source)
        frozendict({  #102 (line in Coconut source)
                piece: Leaf(Key((piece,)), _nested(xs))  #104 (line in Coconut source)
                for piece, xs in _coconut_where_groups_0.items()  #105 (line in Coconut source)
                if piece not in _coconut_where_leaves_0}),  #106 (line in Coconut source)
        frozendict({  #109 (line in Coconut source)
            Key((piece,)): tuple(map(nested, x))  #110 (line in Coconut source)
            for piece, x in _coconut_where_leaves_0.items()  #111 (line in Coconut source)
            if not (isinstance)(x, Value)}))  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nested)  #97 (line in Coconut source)


def tomlDiff(toml1: TOML, toml2: TOML) -> TOML:  #124 (line in Coconut source)
    """
    tomlDiff :: TOML -> TOML -> TOML
    -- what's in the first but not the second, by the names of things
    """  #128 (line in Coconut source)
    return TOML(  #129 (line in Coconut source)
        frozendict(  #130 (line in Coconut source)
            {k: v for k, v in toml1.tomlPairs.items() if k not in toml2.tomlPairs}),  #131 (line in Coconut source)
        differenceWith(_table_diff, toml1.tomlTables, toml2.tomlTables),  #133 (line in Coconut source)
        frozendict({  #134 (line in Coconut source)
            k: left  #135 (line in Coconut source)
            for k, tables in toml1.tomlTableArrays.items()  #136 (line in Coconut source)
            for left in (_tables_diff(tables, toml2.tomlTableArrays.get(k, ())),)  #137 (line in Coconut source)
            if left}))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tomlDiff)  #124 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _table_diff(toml1: TOML, toml2: TOML) -> Maybe[TOML]:  #143 (line in Coconut source)
    _coconut_where_diff_0 = tomlDiff(toml1, toml2)  #145 (line in Coconut source)


    if _coconut_where_diff_0 != TOML():  #144 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_diff_0)  #144 (line in Coconut source)
    return nothing  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_diff)  #143 (line in Coconut source)


def _tables_diff(  #148 (line in Coconut source)
    tables1: T.Tuple[TOML, ...],  #149 (line in Coconut source)
    tables2: T.Tuple[TOML, ...]  #150 (line in Coconut source)
    ) -> T.Tuple[TOML, ...]:  #151 (line in Coconut source)
    return (  #152 (line in Coconut source)
        *(diff for diff in starmap(tomlDiff, zip(tables1, tables2)) if diff != TOML()),  #153 (line in Coconut source)
        *tables1[len(tables2):])  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tables_diff)  #148 (line in Coconut source)


__all__ = [  #158 (line in Coconut source)
    "TOML",  #159 (line in Coconut source)
    "insertKeyVal",  #160 (line in Coconut source)
    "insertKeyAnyVal",  #161 (line in Coconut source)
    "insertTable",  #162 (line in Coconut source)
    "insertTableArrays",  #163 (line in Coconut source)
    "nested",  #164 (line in Coconut source)
    "tomlDiff"]  #165 (line in Coconut source)
