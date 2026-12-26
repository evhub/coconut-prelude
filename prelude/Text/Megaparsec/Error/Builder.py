#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb627708a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Text/Megaparsec/Error/Builder.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Megaparsec.Error.Builder: building ParseErrors, mostly for tests.

    parse(char("a"), "", "b") == Left of a bundle with err(0, utok("b") <> etok("a"))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.base.classes import asTypeOf  #10 (line in Coconut source)
from prelude.Text.Megaparsec.Error import ErrorItem  #11 (line in Coconut source)
from prelude.Text.Megaparsec.Error import ErrorFancy  #11 (line in Coconut source)
from prelude.Text.Megaparsec.Error import Tokens  #11 (line in Coconut source)
from prelude.Text.Megaparsec.Error import Label  #11 (line in Coconut source)
from prelude.Text.Megaparsec.Error import EndOfInput  #11 (line in Coconut source)
from prelude.Text.Megaparsec.Error import ParseError  #11 (line in Coconut source)
from prelude.Text.Megaparsec.Error import TrivialError  #11 (line in Coconut source)
from prelude.Text.Megaparsec.Error import FancyError  #11 (line in Coconut source)
from prelude.Text.Megaparsec.Error import _latest  #11 (line in Coconut source)


class ET(_coconut.NamedTuple("ET", [("unexpected", 'Maybe[ErrorItem]'), ("expected", 'T.FrozenSet[ErrorItem]')])):  #24 (line in Coconut source)
    """
    data ET s = ET (Maybe (ErrorItem (Token s))) (Set (ErrorItem (Token s)))
    -- the parts of a TrivialError, combined with <>
    """  #28 (line in Coconut source)

    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('unexpected', 'expected')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        unexpected: Maybe[ErrorItem]  #24 (line in Coconut source)
        expected: T.FrozenSet[ErrorItem]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unexpected, expected,) = _coconut.data_field_getters(2)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    def __mappend__(self, other: ET) -> ET:  #30 (line in Coconut source)
        return ET(_latest(self.unexpected, other.unexpected), self.expected | other.expected)  #31 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    def __mempty__() -> ET:  #34 (line in Coconut source)
        return ET(nothing, _coconut.frozenset())  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unexpected', 'expected'))  #34 (line in Coconut source)

class EF(_coconut.NamedTuple("EF", [("errors", 'T.FrozenSet[ErrorFancy]')])):  #37 (line in Coconut source)
    """
    newtype EF e = EF (Set (ErrorFancy e))
    -- the parts of a FancyError, combined with <>
    """  #41 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('errors',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        errors: T.FrozenSet[ErrorFancy]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errors,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

    def __mappend__(self, other: EF) -> EF:  #42 (line in Coconut source)
        return EF(self.errors | other.errors)  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    def __mempty__() -> EF:  #45 (line in Coconut source)
        return EF(_coconut.frozenset())  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errors',))  #45 (line in Coconut source)

@_coconut_tco  #48 (line in Coconut source)
def err(offset: int, parts: ET) -> ParseError:  #48 (line in Coconut source)
    """
    err :: Int -> ET s -> ParseError s e
    """  #51 (line in Coconut source)
    _coconut_where_items_0 = (asTypeOf)(parts, ueof)  #53 (line in Coconut source)


    return _coconut_tail_call_of(TrivialError)(offset, _coconut_where_items_0.unexpected, _coconut_where_items_0.expected)  #52 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(err)  #48 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def errFancy(offset: int, parts: EF) -> ParseError:  #56 (line in Coconut source)
    """
    errFancy :: Int -> EF e -> ParseError s e
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(FancyError)(offset, ((asTypeOf)(parts, EF(_coconut.frozenset()))).errors)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errFancy)  #56 (line in Coconut source)


def _unexpect(item: ErrorItem) -> ET:  #63 (line in Coconut source)
    return ET(Just(item), _coconut.frozenset())  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unexpect)  #63 (line in Coconut source)


def _expect(item: ErrorItem) -> ET:  #66 (line in Coconut source)
    return ET(nothing, _coconut.frozenset([item]))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect)  #66 (line in Coconut source)


if TYPE_CHECKING:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def _tokens(toks: T.Any) -> ErrorItem:  #69 (line in Coconut source)

        _coconut_case_toks_0 = toks  #71 (line in Coconut source)
        if not _coconut_case_toks_0:  #71 (line in Coconut source)
            return EndOfInput()  #71 (line in Coconut source)
        _coconut_case_item_0 = toks  #72 (line in Coconut source)
        if _coconut.bool():  #72 (line in Coconut source)
            _coconut_case_toks_1 = _coconut_sentinel  #72 (line in Coconut source)
            return Tokens(_coconut_case_toks_1)  #72 (line in Coconut source)
        _coconut_case_toks_2 = _coconut_sentinel  #73 (line in Coconut source)
        return Tokens(tuple(_coconut_case_toks_2))  #73 (line in Coconut source)


else:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_match_params('0 toks', {"toks": 'T.Any', "return": 'ErrorItem'})  #69 (line in Coconut source)
    def _tokens(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #69 (line in Coconut source)
        if not _coconut_match_check_0:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("toks" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("toks")  #71 (line in Coconut source)
                _coconut_match_set_name_toks = _coconut_match_temp_0  #71 (line in Coconut source)
                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                    _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                toks = _coconut_match_set_name_toks  #71 (line in Coconut source)
                if not toks:  #71 (line in Coconut source)

                    return _coconut_tail_call_of(EndOfInput)()  #71 (line in Coconut source)
                else:  #71 (line in Coconut source)
                    _coconut_match_check_0 = False  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("toks" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("toks")  #72 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, (str, bytes)):  #72 (line in Coconut source)
                    _coconut_match_set_name_toks = _coconut_match_temp_1  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                toks = _coconut_match_set_name_toks  #72 (line in Coconut source)

                return _coconut_tail_call_of(Tokens)(toks)  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #73 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("toks" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("toks")  #73 (line in Coconut source)
                _coconut_match_set_name_toks = _coconut_match_temp_2  #73 (line in Coconut source)
                if not _coconut_match_kwargs:  #73 (line in Coconut source)
                    _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                toks = _coconut_match_set_name_toks  #73 (line in Coconut source)

                return _coconut_tail_call_of(Tokens)(tuple(toks))  #73 (line in Coconut source)



        if _coconut_match_check_0 is False:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tokens', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)




@_coconut_tco  #76 (line in Coconut source)
def _token(tok: T.Any) -> ErrorItem:  #76 (line in Coconut source)
    return _coconut_tail_call_of(_tokens)(  #76 (line in Coconut source)
        tok if (isinstance)(tok, (str, bytes)) else (tok,))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #76 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def _label(name: str) -> ErrorItem:  #81 (line in Coconut source)
    if not name:  #82 (line in Coconut source)
        raise ValueError("Text.Megaparsec.Error.Builder: empty label")  #83 (line in Coconut source)
    return _coconut_tail_call_of(Label)(name)  #84 (line in Coconut source)


#: utok :: Token s -> ET s
#: -- an unexpected token
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label)  #81 (line in Coconut source)


utok = _coconut_base_compose(_token, (_unexpect, 0, False))  #89 (line in Coconut source)

#: utoks :: Tokens s -> ET s
utoks = _coconut_base_compose(_tokens, (_unexpect, 0, False))  #92 (line in Coconut source)

#: ulabel :: String -> ET s
ulabel = _coconut_base_compose(_label, (_unexpect, 0, False))  #95 (line in Coconut source)

#: ueof :: ET s
ueof: ET = _unexpect(EndOfInput())  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)

#: etok :: Token s -> ET s
#: -- an expected token
etok = _coconut_base_compose(_token, (_expect, 0, False))  #102 (line in Coconut source)

#: etoks :: Tokens s -> ET s
etoks = _coconut_base_compose(_tokens, (_expect, 0, False))  #105 (line in Coconut source)

#: elabel :: String -> ET s
elabel = _coconut_base_compose(_label, (_expect, 0, False))  #108 (line in Coconut source)

#: eeof :: ET s
eeof: ET = _expect(EndOfInput())  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)


def fancy(error: ErrorFancy) -> EF:  #114 (line in Coconut source)
    """
    fancy :: ErrorFancy e -> EF e
    """  #117 (line in Coconut source)
    return EF(_coconut.frozenset([error]))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fancy)  #114 (line in Coconut source)


__all__ = [  #121 (line in Coconut source)
    "ET",  #122 (line in Coconut source)
    "EF",  #123 (line in Coconut source)
    "err",  #124 (line in Coconut source)
    "errFancy",  #125 (line in Coconut source)
    "utok",  #126 (line in Coconut source)
    "utoks",  #127 (line in Coconut source)
    "ulabel",  #128 (line in Coconut source)
    "ueof",  #129 (line in Coconut source)
    "etok",  #130 (line in Coconut source)
    "etoks",  #131 (line in Coconut source)
    "elabel",  #132 (line in Coconut source)
    "eeof",  #133 (line in Coconut source)
    "fancy"]  #134 (line in Coconut source)
