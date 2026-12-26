#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5d8d2eb2

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Text/Read/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Read: converting Strings to values.

Besides read and reads, this has the ReadPrec interface that Haskell's
Read instances are written in (see Text.ParserCombinators.ReadPrec):
readPrec reads any value that read knows, at the context's precedence,
lexP reads one Lexeme, and parens(p) also accepts p in any number of
parentheses.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.read import Read  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.read import ReadS  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.read import lex  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.read import readsPrec  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.read import reads  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.read import readParen  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.read import readList  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.read import read  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.base.types import either  #23 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #24 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #24 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import ReadPrec  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import Prec  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import minPrec  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import lift  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import prec  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import step  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import reset  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import get  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import look  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import pfail  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import choice  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import readPrec_to_P  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import readP_to_Prec  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import readPrec_to_S  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import readS_to_Prec  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import _coconut_op_U2b_U2b_U2b  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import _coconut_op_U3c_U2b_U2b  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Text.Read.Lex import Lexeme  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Text.Read.Lex import Char  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Text.Read.Lex import String  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Text.Read.Lex import Punc  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Text.Read.Lex import Ident  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Text.Read.Lex import Symbol  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Text.Read.Lex import Number  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Text.Read.Lex import EOF  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.typevars import TypeForm  #44 (line in Coconut source)
import prelude.Text.Read.Lex as _L  #45 (line in Coconut source)


if TYPE_CHECKING:  #48 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #48 (line in Coconut source)
    @_coconut.typing.overload  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def readEither(s: str) -> Either[str, T.Any]:  #48 (line in Coconut source)
        """
    readEither :: Read a => String -> Either String a
    -- Left contains "Prelude.read: no parse" or
    --  "Prelude.read: ambiguous parse"
    """  #48 (line in Coconut source)

        _coconut_case_typ_0 = _coconut_sentinel  #56 (line in Coconut source)
        try:  #57 (line in Coconut source)
            return Right(read(s, _coconut_case_typ_0))  #58 (line in Coconut source)
        except ValueError as err:  #59 (line in Coconut source)
            return Left(str(err))  #60 (line in Coconut source)



        return None  #56 (line in Coconut source)
    @_coconut.typing.overload  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def readEither(s: str, typ: TypeForm[_coconut_typevar_A_0]) -> Either[str, _coconut_typevar_A_0]:  #48 (line in Coconut source)
        """
    readEither :: Read a => String -> Either String a
    -- Left contains "Prelude.read: no parse" or
    --  "Prelude.read: ambiguous parse"
    """  #48 (line in Coconut source)

        _coconut_case_typ_0 = typ  #56 (line in Coconut source)
        try:  #57 (line in Coconut source)
            return Right(read(s, _coconut_case_typ_0))  #58 (line in Coconut source)
        except ValueError as err:  #59 (line in Coconut source)
            return Left(str(err))  #60 (line in Coconut source)



        return None  #56 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def readEither(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
        """
    readEither :: Read a => String -> Either String a
    -- Left contains "Prelude.read: no parse" or
    --  "Prelude.read: ambiguous parse"
    """  #48 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    @_coconut_match_params('0 s, typ=None')  #48 (line in Coconut source)
    def readEither(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
        """
    readEither :: Read a => String -> Either String a
    -- Left contains "Prelude.read: no parse" or
    --  "Prelude.read: ambiguous parse"
    """  #48 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #48 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #56 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #56 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_0  #56 (line in Coconut source)
                if _coconut_match_temp_1 is _coconut_sentinel:  #56 (line in Coconut source)
                    _coconut_match_temp_1 = None  #56 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_1  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                s = _coconut_match_set_name_s  #56 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #56 (line in Coconut source)

                try:  #57 (line in Coconut source)
                    return Right(read(s, typ))  #58 (line in Coconut source)
                except ValueError as err:  #59 (line in Coconut source)
                    return _coconut_tail_call_of(Left)(str(err))  #60 (line in Coconut source)



        if _coconut_match_check_0 is False:  #48 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def readEither[A]', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




if TYPE_CHECKING:  #63 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #63 (line in Coconut source)
    @_coconut.typing.overload  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def readMaybe(s: str) -> Maybe[T.Any]:  #63 (line in Coconut source)
        """
    readMaybe :: Read a => String -> Maybe a
    """  #63 (line in Coconut source)

        _coconut_case_typ_1 = _coconut_sentinel  #69 (line in Coconut source)
        return either(const(nothing), Just, readEither(s, _coconut_case_typ_1))  #69 (line in Coconut source)


    #: readPrec :: Read a => ReadPrec a
    #: -- reads anything read knows, at the context's precedence
    @_coconut.typing.overload  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def readMaybe(s: str, typ: TypeForm[_coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #63 (line in Coconut source)
        """
    readMaybe :: Read a => String -> Maybe a
    """  #63 (line in Coconut source)

        _coconut_case_typ_1 = typ  #69 (line in Coconut source)
        return either(const(nothing), Just, readEither(s, _coconut_case_typ_1))  #69 (line in Coconut source)




    @_coconut_tco  #63 (line in Coconut source)
    def readMaybe(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
        """
    readMaybe :: Read a => String -> Maybe a
    """  #63 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    @_coconut_match_params('0 s, typ=None')  #63 (line in Coconut source)
    def readMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
        """
    readMaybe :: Read a => String -> Maybe a
    """  #63 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        if not _coconut_match_check_1:  #69 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #69 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #69 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_2  #69 (line in Coconut source)
                if _coconut_match_temp_3 is _coconut_sentinel:  #69 (line in Coconut source)
                    _coconut_match_temp_3 = None  #69 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_3  #69 (line in Coconut source)
                if not _coconut_match_kwargs:  #69 (line in Coconut source)
                    _coconut_match_check_1 = True  #69 (line in Coconut source)
            if _coconut_match_check_1:  #69 (line in Coconut source)
                s = _coconut_match_set_name_s  #69 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #69 (line in Coconut source)

                return _coconut_tail_call_of(either)(const(nothing), Just, readEither(s, typ))  #69 (line in Coconut source)





        if _coconut_match_check_1 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def readMaybe[A]', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




readPrec: ReadPrec = readS_to_Prec(lambda n: _coconut_partial(readsPrec, n))  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)

#: readListPrec :: Read a => ReadPrec [a]
readListPrec: ReadPrec = readS_to_Prec(lambda _: readList)  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)

#: readListDefault :: Read a => ReadS [a]
readListDefault = readList  #80 (line in Coconut source)

#: readListPrecDefault :: Read a => ReadPrec [a]
readListPrecDefault: ReadPrec = readListPrec  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)

#: lexP :: ReadPrec Lexeme
#: -- skips whitespace, then reads one token
lexP: ReadPrec = lift(_L.lex)  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def expectP(lexeme: Lexeme) -> ReadPrec[Unit]:  #90 (line in Coconut source)
    """
    expectP :: Lexeme -> ReadPrec ()
    -- succeeds (consuming it) if the next token is lexeme
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(lift)(_L.expect(lexeme))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectP)  #90 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def paren(p: ReadPrec[_coconut_typevar_A_2]) -> ReadPrec[_coconut_typevar_A_2]:  #98 (line in Coconut source)
    """
    paren :: ReadPrec a -> ReadPrec a
    -- p, at precedence 0, inside one pair of parentheses
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a))((_coconut_op_U2a_U3e)(expectP(Punc("(")), reset(p)), expectP(Punc(")")))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paren)  #98 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #106 (line in Coconut source)

def parens(p: ReadPrec[_coconut_typevar_A_3]) -> ReadPrec[_coconut_typevar_A_3]:  #106 (line in Coconut source)
    """
    parens :: ReadPrec a -> ReadPrec a
    -- p, in any number of parentheses (at precedence 0 inside them)
    """  #110 (line in Coconut source)
    _coconut_where_optional_0: ReadPrec = ReadPrec(lambda n: ((_coconut_op_U2b_U2b_U2b)(p, _coconut_where_mandatory_0)).run(n))  #112 (line in Coconut source)
    _coconut_where_mandatory_0: ReadPrec = paren(_coconut_where_optional_0)  #113 (line in Coconut source)


    return _coconut_where_optional_0  #111 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parens)  #106 (line in Coconut source)


__all__ = [  #116 (line in Coconut source)
    "Read",  #117 (line in Coconut source)
    "ReadS",  #118 (line in Coconut source)
    "lex",  #119 (line in Coconut source)
    "readsPrec",  #120 (line in Coconut source)
    "reads",  #121 (line in Coconut source)
    "readParen",  #122 (line in Coconut source)
    "readList",  #123 (line in Coconut source)
    "read",  #124 (line in Coconut source)
    "readEither",  #125 (line in Coconut source)
    "readMaybe",  #126 (line in Coconut source)
    "readPrec",  #127 (line in Coconut source)
    "readListPrec",  #128 (line in Coconut source)
    "readListDefault",  #129 (line in Coconut source)
    "readListPrecDefault",  #130 (line in Coconut source)
    "Lexeme",  #131 (line in Coconut source)
    "Char",  #132 (line in Coconut source)
    "String",  #133 (line in Coconut source)
    "Punc",  #134 (line in Coconut source)
    "Ident",  #135 (line in Coconut source)
    "Symbol",  #136 (line in Coconut source)
    "Number",  #137 (line in Coconut source)
    "EOF",  #138 (line in Coconut source)
    "lexP",  #139 (line in Coconut source)
    "expectP",  #140 (line in Coconut source)
    "paren",  #141 (line in Coconut source)
    "parens",  #142 (line in Coconut source)
    "ReadPrec",  #143 (line in Coconut source)
    "Prec",  #144 (line in Coconut source)
    "minPrec",  #145 (line in Coconut source)
    "lift",  #146 (line in Coconut source)
    "prec",  #147 (line in Coconut source)
    "step",  #148 (line in Coconut source)
    "reset",  #149 (line in Coconut source)
    "get",  #150 (line in Coconut source)
    "look",  #151 (line in Coconut source)
    "pfail",  #152 (line in Coconut source)
    "choice",  #153 (line in Coconut source)
    "readPrec_to_P",  #154 (line in Coconut source)
    "readP_to_Prec",  #155 (line in Coconut source)
    "readPrec_to_S",  #156 (line in Coconut source)
    "readS_to_Prec", "_coconut_op_U2b_U2b_U2b", "_coconut_op_U3c_U2b_U2b"]  #157 (line in Coconut source)
