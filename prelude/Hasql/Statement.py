#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x33cae4db

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Hasql/Statement.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hasql.Statement: a query, with how its parameters are written and its result
is read.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.Hasql import Decoders  #9 (line in Coconut source)
from prelude.Hasql import Encoders  #9 (line in Coconut source)
from prelude.Hasql.Internal import TypeName  #10 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #13 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #13 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #40 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    class _coconut_data_fields_Statement(_coconut.typing.Tuple['str', 'Encoders.Params[_coconut_typevar_P_0]', 'Decoders.Result[_coconut_typevar_R_0]', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_R_0]):  #13 (line in Coconut source)
        __match_args__ = ('sql', 'encoder', 'decoder', 'isPrepared')  #13 (line in Coconut source)
        def __new__(cls,  #13 (line in Coconut source)
            sql: 'str',  #14 (line in Coconut source)
            encoder: 'Encoders.Params[_coconut_typevar_P_0]',  #15 (line in Coconut source)
            decoder: 'Decoders.Result[_coconut_typevar_R_0]',  #16 (line in Coconut source)
            isPrepared: 'bool'):  #17 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #13 (line in Coconut source)
        @_coconut.property  #13 (line in Coconut source)
        def sql(self) -> 'str':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
        @_coconut.property  #13 (line in Coconut source)
        def encoder(self) -> 'Encoders.Params[_coconut_typevar_P_0]':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
        @_coconut.property  #13 (line in Coconut source)
        def decoder(self) -> 'Decoders.Result[_coconut_typevar_R_0]':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
        @_coconut.property  #13 (line in Coconut source)
        def isPrepared(self) -> 'bool':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    class _coconut_data_fields_Statement(_coconut.NamedTuple("Statement", [("sql", 'str'), ("encoder", 'Encoders.Params[_coconut_typevar_P_0]'), ("decoder", 'Decoders.Result[_coconut_typevar_R_0]'), ("isPrepared", 'bool')]), _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_R_0]):  #13 (line in Coconut source)
        __slots__ = ()  #13 (line in Coconut source)
class Statement(_coconut_data_fields_Statement[_coconut_typevar_P_0, _coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_R_0]):  #13 (line in Coconut source)
    """
    data Statement params result
    -- a Profunctor: lmap changes what it takes, and fmap what it gives
    """  #22 (line in Coconut source)

    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('sql', 'encoder', 'decoder', 'isPrepared')  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        sql: str  #13 (line in Coconut source)
        encoder: Encoders.Params[_coconut_typevar_P_0]  #13 (line in Coconut source)
        decoder: Decoders.Result[_coconut_typevar_R_0]  #13 (line in Coconut source)
        isPrepared: bool  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sql, encoder, decoder, isPrepared,) = _coconut.data_field_getters(4)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)
    def __new__(cls,  #13 (line in Coconut source)
        sql: str,  #14 (line in Coconut source)
        encoder: Encoders.Params[_coconut_typevar_P_0],  #15 (line in Coconut source)
        decoder: Decoders.Result[_coconut_typevar_R_0],  #16 (line in Coconut source)
        isPrepared: bool=True):  #17 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (sql, encoder, decoder, isPrepared))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #13 (line in Coconut source)
        _field_defaults = {"isPrepared": __new__.__defaults__[0]}  #13 (line in Coconut source)

    @property  #24 (line in Coconut source)
    def needs(self) -> frozenset[TypeName]:  #25 (line in Coconut source)
        """The types whose numbers have to be known to run it."""  #26 (line in Coconut source)
        return frozenset([  #27 (line in Coconut source)
            *(name for column in self.encoder.columns for name in column.needs),  #28 (line in Coconut source)
            *self.decoder.needs])  #29 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_B_0]) -> Statement[_coconut_typevar_P_0, _coconut_typevar_B_0]:  #32 (line in Coconut source)
        return Statement(self.sql, self.encoder, self.decoder.__fmap__(func), self.isPrepared)  #33 (line in Coconut source)


    def __mapMaybe__(self, func: _coconut.typing.Callable[[_coconut_typevar_R_0], Maybe[_coconut_typevar_B_1]]) -> Statement[_coconut_typevar_P_0, _coconut_typevar_B_1]:  #35 (line in Coconut source)
        return Statement(  #36 (line in Coconut source)
            self.sql, self.encoder, self.decoder.__mapMaybe__(func), self.isPrepared)  #37 (line in Coconut source)


    def __dimap__(self,  #40 (line in Coconut source)
        before: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_P_0],  #46 (line in Coconut source)
        after: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_B_2]) -> Statement[_coconut_typevar_A_0, _coconut_typevar_B_2]:  #47 (line in Coconut source)
        return Statement(  #44 (line in Coconut source)
            self.sql,  #45 (line in Coconut source)
            self.encoder.__contramap__(before),  #46 (line in Coconut source)
            self.decoder.__fmap__(after),  #47 (line in Coconut source)
            self.isPrepared)  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sql', 'encoder', 'decoder', 'isPrepared'))  #40 (line in Coconut source)

_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #52 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #52 (line in Coconut source)

def preparable(  #52 (line in Coconut source)
    sql: str,  #53 (line in Coconut source)
    encoder: Encoders.Params[_coconut_typevar_P_1],  #54 (line in Coconut source)
    decoder: Decoders.Result[_coconut_typevar_R_1]  #55 (line in Coconut source)
    ) -> Statement[_coconut_typevar_P_1, _coconut_typevar_R_1]:  #56 (line in Coconut source)
    """
    preparable :: Text -> Params params -> Result result -> Statement params result
    -- a statement that each connection prepares once, so that the server only
    --  has to parse and plan it the first time. Its SQL shouldn't be made from
    --  values, or there will be too many of them
    """  #62 (line in Coconut source)
    return Statement(sql, encoder, decoder)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preparable)  #52 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #66 (line in Coconut source)

def unpreparable(  #66 (line in Coconut source)
    sql: str,  #67 (line in Coconut source)
    encoder: Encoders.Params[_coconut_typevar_P_2],  #68 (line in Coconut source)
    decoder: Decoders.Result[_coconut_typevar_R_2]  #69 (line in Coconut source)
    ) -> Statement[_coconut_typevar_P_2, _coconut_typevar_R_2]:  #70 (line in Coconut source)
    """
    unpreparable :: Text -> Params params -> Result result -> Statement params result
    -- a statement that's only used once, such as one that was made for a search
    """  #74 (line in Coconut source)
    return Statement(sql, encoder, decoder, False)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpreparable)  #66 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #78 (line in Coconut source)

def refineResult(  #78 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_1], Either[str, _coconut_typevar_B_3]],  #79 (line in Coconut source)
    stmt: Statement[_coconut_typevar_P_3, _coconut_typevar_A_1]  #80 (line in Coconut source)
    ) -> Statement[_coconut_typevar_P_3, _coconut_typevar_B_3]:  #81 (line in Coconut source)
    """
    refineResult :: (a -> Either Text b) -> Statement params a -> Statement params b
    """  #84 (line in Coconut source)
    return Statement(  #85 (line in Coconut source)
        stmt.sql,  #86 (line in Coconut source)
        stmt.encoder,  #87 (line in Coconut source)
        Decoders.refineResult(func, stmt.decoder),  #88 (line in Coconut source)
        stmt.isPrepared)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refineResult)  #78 (line in Coconut source)


def toSql(stmt: Statement[T.Any, T.Any]) -> str:  #93 (line in Coconut source)
    """
    toSql :: Statement params result -> Text
    """  #96 (line in Coconut source)
    return stmt.sql  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSql)  #93 (line in Coconut source)


__all__ = ["Statement", "preparable", "unpreparable", "refineResult", "toSql"]  #100 (line in Coconut source)
