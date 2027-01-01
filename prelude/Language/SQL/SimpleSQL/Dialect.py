#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x20d13603

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Language/SQL/SimpleSQL/Dialect.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.SQL.SimpleSQL.Dialect: what's different from one database's SQL to
another's. For a dialect of your own, change one of these:

    sqlite = ansi2011._replace(diLimit=True, diAutoincrement=True, diWithoutRowidTables=True)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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




class Dialect(_coconut.NamedTuple("Dialect", [("diKeywords", '_coconut.typing.Sequence[str]'), ("diIdentifierKeywords", '_coconut.typing.Sequence[str]'), ("diAppKeywords", '_coconut.typing.Sequence[str]'), ("diSpecialTypeNames", '_coconut.typing.Sequence[str]'), ("diFetchFirst", 'bool'), ("diLimit", 'bool'), ("diOdbc", 'bool'), ("diBackquotedIden", 'bool'), ("diSquareBracketQuotedIden", 'bool'), ("diAtIdentifier", 'bool'), ("diHashIdentifier", 'bool'), ("diPositionalArg", 'bool'), ("diDollarString", 'bool'), ("diEString", 'bool'), ("diPostgresSymbols", 'bool'), ("diSqlServerSymbols", 'bool'), ("diConvertFunction", 'bool'), ("diAutoincrement", 'bool'), ("diNonCommaSeparatedConstraints", 'bool'), ("diWithoutRowidTables", 'bool'), ("diOptionalColumnTypes", 'bool'), ("diDefaultClausesAsConstraints", 'bool')])):  #9 (line in Coconut source)
    """
    data Dialect
    -- diKeywords can't be names unless they're quoted, diIdentifierKeywords
    --  can still be expressions on their own, and diAppKeywords functions.
    --  diSpecialTypeNames are the types whose names are keywords or more
    --  than one word. The rest is what the dialect has: fetch first and
    --  limit, {d '...'}, `names`, [names], @names, #names, $1, $$strings$$,
    --  e'strings', and so on
    """  #41 (line in Coconut source)


    __slots__ = ()  #9 (line in Coconut source)
    _coconut_is_data = True  #9 (line in Coconut source)
    __match_args__ = ('diKeywords', 'diIdentifierKeywords', 'diAppKeywords', 'diSpecialTypeNames', 'diFetchFirst', 'diLimit', 'diOdbc', 'diBackquotedIden', 'diSquareBracketQuotedIden', 'diAtIdentifier', 'diHashIdentifier', 'diPositionalArg', 'diDollarString', 'diEString', 'diPostgresSymbols', 'diSqlServerSymbols', 'diConvertFunction', 'diAutoincrement', 'diNonCommaSeparatedConstraints', 'diWithoutRowidTables', 'diOptionalColumnTypes', 'diDefaultClausesAsConstraints')  #9 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #9 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #9 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #9 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #9 (line in Coconut source)
    def __eq__(self, other):  #9 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #9 (line in Coconut source)
    def __hash__(self):  #9 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #9 (line in Coconut source)
    if not TYPE_CHECKING:  #9 (line in Coconut source)
        diKeywords: _coconut.typing.Sequence[str]  #9 (line in Coconut source)
        diIdentifierKeywords: _coconut.typing.Sequence[str]  #9 (line in Coconut source)
        diAppKeywords: _coconut.typing.Sequence[str]  #9 (line in Coconut source)
        diSpecialTypeNames: _coconut.typing.Sequence[str]  #9 (line in Coconut source)
        diFetchFirst: bool  #9 (line in Coconut source)
        diLimit: bool  #9 (line in Coconut source)
        diOdbc: bool  #9 (line in Coconut source)
        diBackquotedIden: bool  #9 (line in Coconut source)
        diSquareBracketQuotedIden: bool  #9 (line in Coconut source)
        diAtIdentifier: bool  #9 (line in Coconut source)
        diHashIdentifier: bool  #9 (line in Coconut source)
        diPositionalArg: bool  #9 (line in Coconut source)
        diDollarString: bool  #9 (line in Coconut source)
        diEString: bool  #9 (line in Coconut source)
        diPostgresSymbols: bool  #9 (line in Coconut source)
        diSqlServerSymbols: bool  #9 (line in Coconut source)
        diConvertFunction: bool  #9 (line in Coconut source)
        diAutoincrement: bool  #9 (line in Coconut source)
        diNonCommaSeparatedConstraints: bool  #9 (line in Coconut source)
        diWithoutRowidTables: bool  #9 (line in Coconut source)
        diOptionalColumnTypes: bool  #9 (line in Coconut source)
        diDefaultClausesAsConstraints: bool  #9 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #9 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #9 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #9 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #9 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #9 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (diKeywords, diIdentifierKeywords, diAppKeywords, diSpecialTypeNames, diFetchFirst, diLimit, diOdbc, diBackquotedIden, diSquareBracketQuotedIden, diAtIdentifier, diHashIdentifier, diPositionalArg, diDollarString, diEString, diPostgresSymbols, diSqlServerSymbols, diConvertFunction, diAutoincrement, diNonCommaSeparatedConstraints, diWithoutRowidTables, diOptionalColumnTypes, diDefaultClausesAsConstraints,) = _coconut.data_field_getters(22)  #9 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #9 (line in Coconut source)
    def __new__(cls,  #9 (line in Coconut source)
        diKeywords: _coconut.typing.Sequence[str],  #10 (line in Coconut source)
        diIdentifierKeywords: _coconut.typing.Sequence[str]=(),  #11 (line in Coconut source)
        diAppKeywords: _coconut.typing.Sequence[str]=(),  #12 (line in Coconut source)
        diSpecialTypeNames: _coconut.typing.Sequence[str]=(),  #13 (line in Coconut source)
        diFetchFirst: bool=False,  #14 (line in Coconut source)
        diLimit: bool=False,  #15 (line in Coconut source)
        diOdbc: bool=False,  #16 (line in Coconut source)
        diBackquotedIden: bool=False,  #17 (line in Coconut source)
        diSquareBracketQuotedIden: bool=False,  #18 (line in Coconut source)
        diAtIdentifier: bool=False,  #19 (line in Coconut source)
        diHashIdentifier: bool=False,  #20 (line in Coconut source)
        diPositionalArg: bool=False,  #21 (line in Coconut source)
        diDollarString: bool=False,  #22 (line in Coconut source)
        diEString: bool=False,  #23 (line in Coconut source)
        diPostgresSymbols: bool=False,  #24 (line in Coconut source)
        diSqlServerSymbols: bool=False,  #25 (line in Coconut source)
        diConvertFunction: bool=False,  #26 (line in Coconut source)
        diAutoincrement: bool=False,  #27 (line in Coconut source)
        diNonCommaSeparatedConstraints: bool=False,  #28 (line in Coconut source)
        diWithoutRowidTables: bool=False,  #29 (line in Coconut source)
        diOptionalColumnTypes: bool=False,  #30 (line in Coconut source)
        diDefaultClausesAsConstraints: bool=False):  #31 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (diKeywords, diIdentifierKeywords, diAppKeywords, diSpecialTypeNames, diFetchFirst, diLimit, diOdbc, diBackquotedIden, diSquareBracketQuotedIden, diAtIdentifier, diHashIdentifier, diPositionalArg, diDollarString, diEString, diPostgresSymbols, diSqlServerSymbols, diConvertFunction, diAutoincrement, diNonCommaSeparatedConstraints, diWithoutRowidTables, diOptionalColumnTypes, diDefaultClausesAsConstraints))  #9 (line in Coconut source)
    if not TYPE_CHECKING:  #9 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7], 9: __new__.__defaults__[8], 10: __new__.__defaults__[9], 11: __new__.__defaults__[10], 12: __new__.__defaults__[11], 13: __new__.__defaults__[12], 14: __new__.__defaults__[13], 15: __new__.__defaults__[14], 16: __new__.__defaults__[15], 17: __new__.__defaults__[16], 18: __new__.__defaults__[17], 19: __new__.__defaults__[18], 20: __new__.__defaults__[19], 21: __new__.__defaults__[20]}  #9 (line in Coconut source)
        _field_defaults = {"diIdentifierKeywords": __new__.__defaults__[0], "diAppKeywords": __new__.__defaults__[1], "diSpecialTypeNames": __new__.__defaults__[2], "diFetchFirst": __new__.__defaults__[3], "diLimit": __new__.__defaults__[4], "diOdbc": __new__.__defaults__[5], "diBackquotedIden": __new__.__defaults__[6], "diSquareBracketQuotedIden": __new__.__defaults__[7], "diAtIdentifier": __new__.__defaults__[8], "diHashIdentifier": __new__.__defaults__[9], "diPositionalArg": __new__.__defaults__[10], "diDollarString": __new__.__defaults__[11], "diEString": __new__.__defaults__[12], "diPostgresSymbols": __new__.__defaults__[13], "diSqlServerSymbols": __new__.__defaults__[14], "diConvertFunction": __new__.__defaults__[15], "diAutoincrement": __new__.__defaults__[16], "diNonCommaSeparatedConstraints": __new__.__defaults__[17], "diWithoutRowidTables": __new__.__defaults__[18], "diOptionalColumnTypes": __new__.__defaults__[19], "diDefaultClausesAsConstraints": __new__.__defaults__[20]}  #9 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('diKeywords', 'diIdentifierKeywords', 'diAppKeywords', 'diSpecialTypeNames', 'diFetchFirst', 'diLimit', 'diOdbc', 'diBackquotedIden', 'diSquareBracketQuotedIden', 'diAtIdentifier', 'diHashIdentifier', 'diPositionalArg', 'diDollarString', 'diEString', 'diPostgresSymbols', 'diSqlServerSymbols', 'diConvertFunction', 'diAutoincrement', 'diNonCommaSeparatedConstraints', 'diWithoutRowidTables', 'diOptionalColumnTypes', 'diDefaultClausesAsConstraints'))  #9 (line in Coconut source)

_KEYWORDS: _coconut.typing.Sequence[str] = tuple("""
    all allocate alter and are array as asensitive asymmetric at atomic authorization
    begin between bigint binary blob boolean both by call called cascaded case cast char
    character check clob close collate column commit condition connect constraint
    corresponding create cross cube current cursor cycle date deallocate dec decimal
    declare delete deref describe deterministic disconnect distinct double drop dynamic
    each else end end-exec equals escape except exec execute exists exp external extract
    fetch filter float for foreign free from full function get global grant group groups
    having hold identity in indicator inner inout insensitive insert int integer
    intersect interval into is join language large lateral leading left like like_regex
    local localtime localtimestamp match member merge method modifies multiset national
    natural nchar nclob new no none normalize not ntile numeric octet_length
    occurrences_regex of offset old on only open or order out outer over overlaps
    overlay parameter partition percent period portion position position_regex precedes
    precision prepare primary procedure range reads real recursive ref references
    referencing release result return returns revoke right rollback rollup rows
    savepoint scope scroll search select sensitive set similar smallint specific
    specifictype sql sqlexception sqlstate sqlwarning static submultiset substring_regex
    succeeds symmetric system table tablesample then time timestamp timezone_hour
    timezone_minute to trailing translate translate_regex translation treat trigger
    truncate uescape union unique unnest update upper using values value_of varbinary
    varchar varying versioning when whenever where window with within without
""".split())  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)

_TYPE_NAMES: _coconut.typing.Sequence[str] = (  #68 (line in Coconut source)
    "double precision",  #69 (line in Coconut source)
    "character varying",  #70 (line in Coconut source)
    "char varying",  #71 (line in Coconut source)
    "character large object",  #72 (line in Coconut source)
    "char large object",  #73 (line in Coconut source)
    "national character",  #74 (line in Coconut source)
    "national char",  #75 (line in Coconut source)
    "national character varying",  #76 (line in Coconut source)
    "national char varying",  #77 (line in Coconut source)
    "national character large object",  #78 (line in Coconut source)
    "nchar large object",  #79 (line in Coconut source)
    "nchar varying",  #80 (line in Coconut source)
    "bit varying",  #81 (line in Coconut source)
    "binary large object",  #82 (line in Coconut source)
    "binary varying",  #83 (line in Coconut source)
    "array",  #84 (line in Coconut source)
    "bigint",  #85 (line in Coconut source)
    "binary",  #86 (line in Coconut source)
    "blob",  #87 (line in Coconut source)
    "boolean",  #88 (line in Coconut source)
    "char",  #89 (line in Coconut source)
    "character",  #90 (line in Coconut source)
    "clob",  #91 (line in Coconut source)
    "date",  #92 (line in Coconut source)
    "dec",  #93 (line in Coconut source)
    "decimal",  #94 (line in Coconut source)
    "double",  #95 (line in Coconut source)
    "float",  #96 (line in Coconut source)
    "int",  #97 (line in Coconut source)
    "integer",  #98 (line in Coconut source)
    "nchar",  #99 (line in Coconut source)
    "nclob",  #100 (line in Coconut source)
    "numeric",  #101 (line in Coconut source)
    "real",  #102 (line in Coconut source)
    "smallint",  #103 (line in Coconut source)
    "time",  #104 (line in Coconut source)
    "timestamp",  #105 (line in Coconut source)
    "varchar",  #106 (line in Coconut source)
    "varbinary")  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)


#: ansi2011 :: Dialect
ansi2011: Dialect = Dialect(  #112 (line in Coconut source)
    diKeywords=_KEYWORDS,  #113 (line in Coconut source)
    diAppKeywords=("set",),  #114 (line in Coconut source)
    diSpecialTypeNames=_TYPE_NAMES,  #115 (line in Coconut source)
    diFetchFirst=True)  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)

_with_limit: Dialect = ansi2011._replace(diKeywords=("limit", *_KEYWORDS), diLimit=True)  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)

#: mysql :: Dialect
mysql: Dialect = _with_limit._replace(diFetchFirst=False, diBackquotedIden=True)  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)

#: postgres :: Dialect
postgres: Dialect = _with_limit._replace(  #125 (line in Coconut source)
    diPositionalArg=True,  #126 (line in Coconut source)
    diDollarString=True,  #127 (line in Coconut source)
    diEString=True,  #128 (line in Coconut source)
    diPostgresSymbols=True)  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)

#: oracle :: Dialect
oracle: Dialect = ansi2011  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)

#: sqlserver :: Dialect
sqlserver: Dialect = ansi2011._replace(  #136 (line in Coconut source)
    diSquareBracketQuotedIden=True,  #137 (line in Coconut source)
    diAtIdentifier=True,  #138 (line in Coconut source)
    diHashIdentifier=True,  #139 (line in Coconut source)
    diOdbc=True,  #140 (line in Coconut source)
    diSqlServerSymbols=True,  #141 (line in Coconut source)
    diConvertFunction=True)  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)


__all__ = [  #146 (line in Coconut source)
    "Dialect",  #147 (line in Coconut source)
    "ansi2011",  #148 (line in Coconut source)
    "mysql",  #149 (line in Coconut source)
    "postgres",  #150 (line in Coconut source)
    "oracle",  #151 (line in Coconut source)
    "sqlserver"]  #152 (line in Coconut source)
