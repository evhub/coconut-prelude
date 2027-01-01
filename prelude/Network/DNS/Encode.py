#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb499268e

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Network/DNS/Encode.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.DNS.Encode (the dns package): messages as bytes.

A name that has been in the message already, or the end of one, is only a
pointer to where it was. (So a message is made of pieces, some of which can
only be written when it's known what comes before them.)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.Data.IP import IPv4  #12 (line in Coconut source)
from prelude.Data.IP import addrBits  #12 (line in Coconut source)
from prelude.Data.IP import makeAddrRange  #12 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Network.DNS.Types")  # NOQA (nearly all of them)  #13 (line in Coconut source)
from prelude.Network.DNS.Types import *  # NOQA (nearly all of them)  #13 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (nearly all of them)  #13 (line in Coconut source)
from prelude.Network.DNS.Utils import _parse_label  #14 (line in Coconut source)


# Pieces:


class _Name(_coconut.NamedTuple("_Name", [("dom", 'Domain'), ("sep", 'str')])):  #20 (line in Coconut source)
    """A domain, whose first label ends with that separator."""  #21 (line in Coconut source)


    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('dom', 'sep')  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        dom: Domain  #20 (line in Coconut source)
        sep: str  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dom, sep,) = _coconut.data_field_getters(2)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    def __new__(cls, dom: Domain, sep: str="."):  #20 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (dom, sep))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #20 (line in Coconut source)
        _field_defaults = {"sep": __new__.__defaults__[0]}  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dom', 'sep'))  #20 (line in Coconut source)

class _Sized(_coconut.NamedTuple("_Sized", [("pieces", 'T.Any')])):  #24 (line in Coconut source)
    """Pieces with their length (in two bytes) before them."""  #25 (line in Coconut source)


    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('pieces',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        pieces: T.Any  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pieces,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pieces',))  #24 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    _Piece = _coconut.TypeAliasType("_Piece", '_coconut.typing.Union[bytes, _Name, _Sized]')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _Piece = _coconut_type_alias('_Piece', '_coconut.typing.Union[bytes, _Name, _Sized]', _coconut.globals())  #28 (line in Coconut source)


#: what's written, and where the names in it are
if TYPE_CHECKING:  #31 (line in Coconut source)
    _Written = _coconut.TypeAliasType("_Written", '(_coconut.typing.Tuple[bytes, T.Dict[str, int]])')  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _Written = _coconut_type_alias('_Written', '(_coconut.typing.Tuple[bytes, T.Dict[str, int]])', _coconut.globals())  #31 (line in Coconut source)



def _assembled(pieces: _coconut.typing.Iterable[_Piece]) -> bytes:  #34 (line in Coconut source)
    return reduce(_write, pieces, (b"", {}))[0]  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assembled)  #34 (line in Coconut source)


if TYPE_CHECKING:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def _write(written: _Written, piece: _Piece) -> _Written:  #37 (line in Coconut source)
        """What's written with another piece after it."""  #37 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #37 (line in Coconut source)
            if _coconut.isinstance(written, _coconut.tuple) and _coconut.len(written) == 2:  #37 (line in Coconut source)
                if _coconut.isinstance(piece, bytes) or _coconut.isinstance(piece, _Name) or _coconut.isinstance(piece, _Sized):  #37 (line in Coconut source)
                    pass  #37 (line in Coconut source)
                else:  #37 (line in Coconut source)
                    _coconut.match_must_be_total(piece)  #37 (line in Coconut source)
            else:  #37 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(written, written if not _coconut.isinstance(written, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #37 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((written,)))  #40 (line in Coconut source)
        _coconut_case_item_0 = written  #40 (line in Coconut source)
        if _coconut.isinstance(piece, bytes) and _coconut.bool():  #40 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #40 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #40 (line in Coconut source)
            _coconut_case_out_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #40 (line in Coconut source)
            _coconut_case_names_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #40 (line in Coconut source)
            _coconut_case_piece_0 = piece  #40 (line in Coconut source)
            return (_coconut_case_out_0 + _coconut_case_piece_0, _coconut_case_names_0)  #40 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((written,)))  #41 (line in Coconut source)
        _coconut_case_item_1 = written  #41 (line in Coconut source)
        if _coconut.isinstance(piece, _Name) and _coconut.bool():  #41 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #41 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #41 (line in Coconut source)
            _coconut_case_out_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)
            _coconut_case_names_1 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)
            dom = piece.dom  #41 (line in Coconut source)
            sep = piece.sep  #41 (line in Coconut source)
            return _write_name(_coconut_case_out_1, _coconut_case_names_1, dom, sep)  #41 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((written,)))  #42 (line in Coconut source)
        _coconut_case_item_2 = written  #42 (line in Coconut source)
        if _coconut.isinstance(piece, _Sized) and _coconut.bool():  #42 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #42 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #42 (line in Coconut source)
            _coconut_case_out_2 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)
            _coconut_case_names_2 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)
            pieces = piece.pieces  #42 (line in Coconut source)
            full, new_names = reduce(_write, pieces, (_coconut_case_out_2 + b"\0\0", _coconut_case_names_2))  #43 (line in Coconut source)
            return (_coconut_case_out_2 + _word(len(full) - len(_coconut_case_out_2) - 2) + full[len(_coconut_case_out_2) + 2:], new_names)  #44 (line in Coconut source)


        raise _coconut.NotImplementedError  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    @_coconut_match_params('1 written, piece', {"written": '_Written', "piece": '_Piece', "return": '_Written'})  #37 (line in Coconut source)
    def _write(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #37 (line in Coconut source)
        """What's written with another piece after it."""  #37 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #37 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #37 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #37 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #37 (line in Coconut source)
        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("piece" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #40 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("piece")  #40 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut.isinstance(_coconut_match_temp_1, bytes if TYPE_CHECKING or _coconut_type(bytes) is _coconut_type else _coconut_checkable(bytes))) and ((bytes is _coconut.bytes or _coconut_match_fields(_coconut_match_temp_1, bytes, 'bytes', 0) is not None)):  #40 (line in Coconut source)
                    _coconut_match_set_name_out = _coconut_match_temp_0[0]  #40 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_0[1]  #40 (line in Coconut source)
                    _coconut_match_set_name_piece = _coconut_match_temp_1  #40 (line in Coconut source)
                    if not _coconut_match_kwargs:  #40 (line in Coconut source)
                        _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                out = _coconut_match_set_name_out  #40 (line in Coconut source)
                names = _coconut_match_set_name_names  #40 (line in Coconut source)
                piece = _coconut_match_set_name_piece  #40 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #40 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((out, names), bytes() as piece)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #40 (line in Coconut source)

                return (out + piece, names)  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if not TYPE_CHECKING:  #41 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #41 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
                if _coconut_match_args_len == 2:  #41 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #41 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #41 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2) and (_coconut.isinstance(_coconut_match_temp_3, _Name if TYPE_CHECKING or _coconut_type(_Name) is _coconut_type else _coconut_checkable(_Name))):  #41 (line in Coconut source)
                        _coconut_match_set_name_out = _coconut_match_temp_2[0]  #41 (line in Coconut source)
                        _coconut_match_set_name_names = _coconut_match_temp_2[1]  #41 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _Name and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, _Name, '_Name', 2)  #41 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #41 (line in Coconut source)
                            _coconut_match_set_name_dom = _coconut_match_temp_4[0]  #41 (line in Coconut source)
                            _coconut_match_set_name_sep = _coconut_match_temp_4[1]  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_0 = True  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    out = _coconut_match_set_name_out  #41 (line in Coconut source)
                    names = _coconut_match_set_name_names  #41 (line in Coconut source)
                    dom = _coconut_match_set_name_dom  #41 (line in Coconut source)
                    sep = _coconut_match_set_name_sep  #41 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #41 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((out, names), _Name(dom, sep))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #41 (line in Coconut source)

                    return _coconut_tail_call_of(_write_name)(out, names, dom, sep)  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #42 (line in Coconut source)
                if _coconut_match_args_len == 2:  #42 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #42 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #42 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2) and (_coconut.isinstance(_coconut_match_temp_6, _Sized if TYPE_CHECKING or _coconut_type(_Sized) is _coconut_type else _coconut_checkable(_Sized))):  #42 (line in Coconut source)
                        _coconut_match_set_name_out = _coconut_match_temp_5[0]  #42 (line in Coconut source)
                        _coconut_match_set_name_names = _coconut_match_temp_5[1]  #42 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Sized and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, _Sized, '_Sized', 1)  #42 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #42 (line in Coconut source)
                            _coconut_match_set_name_pieces = _coconut_match_temp_7[0]  #42 (line in Coconut source)
                            if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                _coconut_match_check_0 = True  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    out = _coconut_match_set_name_out  #42 (line in Coconut source)
                    names = _coconut_match_set_name_names  #42 (line in Coconut source)
                    pieces = _coconut_match_set_name_pieces  #42 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #42 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((out, names), _Sized(pieces))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #42 (line in Coconut source)

                    full, new_names = reduce(_write, pieces, (out + b"\0\0", names))  #43 (line in Coconut source)
                    return (out + _word(len(full) - len(out) - 2) + full[len(out) + 2:], new_names)  #44 (line in Coconut source)



        if _coconut_match_check_0 is False:  #37 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write', _coconut_match_args, _coconut_match_kwargs)  #37 (line in Coconut source)




if TYPE_CHECKING:  #47 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def _write_name(out: bytes, names: T.Dict[str, int], dom: Domain, sep: str) -> _Written:  #47 (line in Coconut source)

        if (dom == "" or dom == "."):  #49 (line in Coconut source)
            return (out + b"\0", names)  #49 (line in Coconut source)
        if dom in names:  #50 (line in Coconut source)
            return (out + _word(names[dom] | 0xc000), names)  #50 (line in Coconut source)
        label, rest = _first_label(sep, dom)  #52 (line in Coconut source)
        # (a pointer has no room for what's further on)
        new_names = names if len(out) > 0x3fff else names | {dom: len(out)}  #54 (line in Coconut source)
        return _write_name(out + _with_length(label), new_names, rest, ".")  #55 (line in Coconut source)


else:  #47 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    @_coconut_match_params('0 out, names, dom, sep', {"out": 'bytes', "names": 'T.Dict[str, int]', "dom": 'Domain', "sep": 'str', "return": '_Written'})  #47 (line in Coconut source)
    def _write_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)

        while True:  #47 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #47 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
            if not _coconut_match_check_1:  #49 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("out" not in _coconut_match_kwargs) and ("names" not in _coconut_match_kwargs):  #49 (line in Coconut source)
                    _coconut_match_set_name_out = _coconut_match_args[0]  #49 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_args[1]  #49 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2]  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_1 = True  #49 (line in Coconut source)
                if _coconut_match_check_1:  #49 (line in Coconut source)
                    _coconut_match_check_1 = False  #49 (line in Coconut source)
                    if not _coconut_match_check_1:  #49 (line in Coconut source)
                        if _coconut_match_temp_8 == "":  #49 (line in Coconut source)
                            _coconut_match_check_1 = True  #49 (line in Coconut source)

                    if not _coconut_match_check_1:  #49 (line in Coconut source)
                        if _coconut_match_temp_8 == ".":  #49 (line in Coconut source)
                            _coconut_match_check_1 = True  #49 (line in Coconut source)

                if _coconut_match_check_1:  #49 (line in Coconut source)
                    out = _coconut_match_set_name_out  #49 (line in Coconut source)
                    names = _coconut_match_set_name_names  #49 (line in Coconut source)

                    return (out + b"\0", names)  #49 (line in Coconut source)

            if not _coconut_match_check_1:  #50 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("out" not in _coconut_match_kwargs) and ("names" not in _coconut_match_kwargs) and ("dom" not in _coconut_match_kwargs):  #50 (line in Coconut source)
                    _coconut_match_set_name_out = _coconut_match_args[0]  #50 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_args[1]  #50 (line in Coconut source)
                    _coconut_match_set_name_dom = _coconut_match_args[2]  #50 (line in Coconut source)
                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                        _coconut_match_check_1 = True  #50 (line in Coconut source)
                if _coconut_match_check_1:  #50 (line in Coconut source)
                    out = _coconut_match_set_name_out  #50 (line in Coconut source)
                    names = _coconut_match_set_name_names  #50 (line in Coconut source)
                    dom = _coconut_match_set_name_dom  #50 (line in Coconut source)
                    if dom in names:  #50 (line in Coconut source)

                        return (out + _word(names[dom] | 0xc000), names)  #50 (line in Coconut source)
                    else:  #50 (line in Coconut source)
                        _coconut_match_check_1 = False  #50 (line in Coconut source)

            if not _coconut_match_check_1:  #51 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("out" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("names" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("dom" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("sep" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("out")  #51 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("names")  #51 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("dom")  #51 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("sep")  #51 (line in Coconut source)
                    _coconut_match_set_name_out = _coconut_match_temp_9  #51 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_10  #51 (line in Coconut source)
                    _coconut_match_set_name_dom = _coconut_match_temp_11  #51 (line in Coconut source)
                    _coconut_match_set_name_sep = _coconut_match_temp_12  #51 (line in Coconut source)
                    if not _coconut_match_kwargs:  #51 (line in Coconut source)
                        _coconut_match_check_1 = True  #51 (line in Coconut source)
                if _coconut_match_check_1:  #51 (line in Coconut source)
                    out = _coconut_match_set_name_out  #51 (line in Coconut source)
                    names = _coconut_match_set_name_names  #51 (line in Coconut source)
                    dom = _coconut_match_set_name_dom  #51 (line in Coconut source)
                    sep = _coconut_match_set_name_sep  #51 (line in Coconut source)

                    label, rest = _first_label(sep, dom)  #52 (line in Coconut source)

                    new_names = names if len(out) > 0x3fff else names | {dom: len(out)}  #54 (line in Coconut source)
                    try:  #55 (line in Coconut source)
                        _coconut_tre_check_0 = _write_name is _coconut_recursive_func_0  #55 (line in Coconut source)
                    except _coconut.NameError:  #55 (line in Coconut source)
                        _coconut_tre_check_0 = False  #55 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #55 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (out + _with_length(label), new_names, rest, ".",), {}  #55 (line in Coconut source)
                        continue  #55 (line in Coconut source)
                    else:  #55 (line in Coconut source)
                        return _coconut_tail_call_of(_write_name)(out + _with_length(label), new_names, rest, ".")  #55 (line in Coconut source)




            if _coconut_match_check_1 is False:  #47 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _write_name', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)
            return None  #47 (line in Coconut source)

    _coconut_recursive_func_0 = _write_name  #47 (line in Coconut source)



@_coconut_tco  #58 (line in Coconut source)
def _first_label(sep: str, dom: Domain) -> (_coconut.typing.Tuple[bytes, Domain]):  #58 (line in Coconut source)
    """The first label of a domain, or of a mailbox, which might be written with a dot."""  #59 (line in Coconut source)
    while True:  #58 (line in Coconut source)
        _coconut_case_match_to_0 = _parse_label(sep, dom)  #59 (line in Coconut source)
        if not TYPE_CHECKING:  #61 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_sentinel  #61 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
        if TYPE_CHECKING:  #61 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #61 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #61 (line in Coconut source)
            err = _coconut.unmatched  #61 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #61 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #61 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_14[0]  #61 (line in Coconut source)
                _coconut_case_match_check_0 = True  #61 (line in Coconut source)
        if _coconut_case_match_check_0:  #61 (line in Coconut source)
            err = _coconut_match_set_name_err  #61 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #61 (line in Coconut source)
            raise err  #62 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #63 (line in Coconut source)
            if not TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))  #63 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #63 (line in Coconut source)
                if TYPE_CHECKING:  #63 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #63 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #63 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #63 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #63 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13[0]  #63 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2) and (_coconut_match_temp_15[1] == ""):  #63 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #63 (line in Coconut source)
                if _coconut_case_match_check_0 and not (sep != "."):  #63 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #63 (line in Coconut source)
                    if not TYPE_CHECKING:  #63 (line in Coconut source)
                        _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))  #63 (line in Coconut source)

                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #63 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((_, ""))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #63 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #63 (line in Coconut source)
                if TYPE_CHECKING:  #63 (line in Coconut source)
                    assert sep != "."  #63 (line in Coconut source)
                try:  #64 (line in Coconut source)
                    _coconut_tre_check_0 = _first_label is _coconut_recursive_func_1  #64 (line in Coconut source)
                except _coconut.NameError:  #64 (line in Coconut source)
                    _coconut_tre_check_0 = False  #64 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #64 (line in Coconut source)
                    (sep, dom,) = (".", dom,)  #64 (line in Coconut source)
                    continue  #64 (line in Coconut source)
                else:  #64 (line in Coconut source)
                    return _coconut_tail_call_of(_first_label)(".", dom)  #64 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #65 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #65 (line in Coconut source)
                if TYPE_CHECKING:  #65 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #65 (line in Coconut source)
                    _coconut_match_set_name_label = _coconut.unmatched  #65 (line in Coconut source)
                    label = _coconut.unmatched  #65 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #65 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_13 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #65 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #65 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[0]  #65 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2):  #65 (line in Coconut source)
                            _coconut_match_set_name_label = _coconut_match_temp_17[0]  #65 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #65 (line in Coconut source)
                if _coconut_case_match_check_0:  #65 (line in Coconut source)
                    label = _coconut_match_set_name_label  #65 (line in Coconut source)
                if _coconut_case_match_check_0 and not (len(label) > 63):  #65 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #65 (line in Coconut source)
                    if not TYPE_CHECKING:  #65 (line in Coconut source)
                        _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))  #65 (line in Coconut source)

                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #65 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((label, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #65 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #65 (line in Coconut source)
                if TYPE_CHECKING:  #65 (line in Coconut source)
                    assert len(label) > 63  #65 (line in Coconut source)
                raise IllegalDomain()  #66 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #67 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #67 (line in Coconut source)
                if TYPE_CHECKING:  #67 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #67 (line in Coconut source)
                    _coconut_match_set_name_split = _coconut.unmatched  #67 (line in Coconut source)
                    split = _coconut.unmatched  #67 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #67 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_13 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #67 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #67 (line in Coconut source)
                        _coconut_match_set_name_split = _coconut_match_temp_18[0]  #67 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #67 (line in Coconut source)
                if _coconut_case_match_check_0:  #67 (line in Coconut source)
                    split = _coconut_match_set_name_split  #67 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #67 (line in Coconut source)
                return split  #68 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #60 (line in Coconut source)
                    _coconut.match_already_handled()  #60 (line in Coconut source)
                else:  #60 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #60 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #60 (line in Coconut source)
        return None  #58 (line in Coconut source)
_coconut_recursive_func_1 = _first_label  #58 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_label)  #58 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _byte(n: int) -> bytes:  #71 (line in Coconut source)
    return _coconut_tail_call_of((n % 2**8).to_bytes)(1, "big")  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_byte)  #71 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def _word(n: int) -> bytes:  #74 (line in Coconut source)
    return _coconut_tail_call_of((n % 2**16).to_bytes)(2, "big")  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word)  #74 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _long(n: int) -> bytes:  #77 (line in Coconut source)
    return _coconut_tail_call_of((n % 2**32).to_bytes)(4, "big")  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_long)  #77 (line in Coconut source)


def _with_length(value: bytes) -> bytes:  #80 (line in Coconut source)
    return _byte(len(value)) + value  #80 (line in Coconut source)


# What messages are made of:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_length)  #80 (line in Coconut source)


def _message(msg: DNSMessage) -> T.List[_Piece]:  #86 (line in Coconut source)
    # (without EDNS, there's no room for a number over 15)
    _coconut_where_rcode_0 = (  #93 (line in Coconut source)
        FormatErr  #94 (line in Coconut source)
        if (isinstance)(msg.ednsHeader, NoEDNS) and msg.header.flags.rcode.fromRCODE >= 16  #95 (line in Coconut source)
        else msg.header.flags.rcode)  #96 (line in Coconut source)
    _coconut_where_additional_0 = [  #98 (line in Coconut source)
        *mapEDNS(msg.ednsHeader, lambda edns: [_edns(_coconut_where_rcode_0, edns),], []),  #99 (line in Coconut source)
        *msg.additional]  #100 (line in Coconut source)


    return [*_header(msg.header._replace(flags=msg.header.flags._replace(rcode=_coconut_where_rcode_0))),  #87 (line in Coconut source)
        *map(_coconut_base_compose(len, (_word, 0, False)), (msg.question, msg.answer, msg.authority, _coconut_where_additional_0)),  #88 (line in Coconut source)
        *flatten(map(_question, msg.question)),  #89 (line in Coconut source)
        *flatten(map(_record, [*msg.answer, *msg.authority, *_coconut_where_additional_0]))]  #90 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message)  #86 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _edns(rcode: RCODE, edns: EDNS) -> ResourceRecord:  #104 (line in Coconut source)
    """The record that has EDNS's settings, in place of its class and its time to live."""  #105 (line in Coconut source)
    return _coconut_tail_call_of(ResourceRecord)(  #106 (line in Coconut source)
        ".",  #107 (line in Coconut source)
        OPT,  #108 (line in Coconut source)
        max(minUdpSize, min(edns.ednsUdpSize, maxUdpSize)),  #109 (line in Coconut source)
        (rcode.fromRCODE & 0xff0) << 20  #110 (line in Coconut source)
        | edns.ednsVersion << 16  #111 (line in Coconut source)
        | edns.ednsDnssecOk << 15,  #112 (line in Coconut source)
        RD_OPT(edns.ednsOptions))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edns)  #104 (line in Coconut source)


def _header(hd: DNSHeader) -> T.List[_Piece]:  #117 (line in Coconut source)
    return [_word(hd.identifier), _flags(hd.flags)]  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #117 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _flags(flags: DNSFlags) -> bytes:  #120 (line in Coconut source)
    return _coconut_tail_call_of(_word)(  #120 (line in Coconut source)
        ((isinstance)(flags.qOrR, QR_Response)) << 15  #121 (line in Coconut source)
        | fromOPCODE(flags.opcode) << 11  #122 (line in Coconut source)
        | flags.authAnswer << 10  #123 (line in Coconut source)
        | flags.trunCation << 9  #124 (line in Coconut source)
        | flags.recDesired << 8  #125 (line in Coconut source)
        | flags.recAvailable << 7  #126 (line in Coconut source)
        | flags.authenData << 5  #127 (line in Coconut source)
        | flags.chkDisable << 4  #128 (line in Coconut source)
        | flags.rcode.fromRCODE & 0xf)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flags)  #120 (line in Coconut source)


def _question(q: Question) -> T.List[_Piece]:  #133 (line in Coconut source)
    return [_Name(q.qname), _word(q.qtype.fromTYPE), _word(classIN)]  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_question)  #133 (line in Coconut source)


def _record(rr: ResourceRecord) -> T.List[_Piece]:  #138 (line in Coconut source)
    return [_Name(rr.rrname),  #139 (line in Coconut source)
        _word(rr.rrtype.fromTYPE),  #140 (line in Coconut source)
        _word(rr.rrclass),  #141 (line in Coconut source)
        _long(rr.rrttl),  #142 (line in Coconut source)
        _Sized(_rdata(rr.rdata))]  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record)  #138 (line in Coconut source)


if TYPE_CHECKING:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def _rdata(rd: RData) -> T.List[_Piece]:  #147 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #147 (line in Coconut source)
            _coconut.match_must_be_class(RD_SOA)  #147 (line in Coconut source)
            if _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_A, 1)[0] or RD_A) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_AAAA, 1)[0] or RD_AAAA) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_NS, 1)[0] or RD_NS) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_CNAME, 1)[0] or RD_CNAME) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_PTR, 1)[0] or RD_PTR) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_DNAME, 1)[0] or RD_DNAME) or _coconut.isinstance(rd, RD_SOA) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_NULL, 1)[0] or RD_NULL) or _coconut.isinstance(rd, _coconut.unhandled_data_type(UnknownRData, 1)[0] or UnknownRData) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_MX, 2)[0] or RD_MX) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_TXT, 1)[0] or RD_TXT) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_RP, 2)[0] or RD_RP) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_SRV, 4)[0] or RD_SRV) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_OPT, 1)[0] or RD_OPT) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_DS, 4)[0] or RD_DS) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_CDS, 4)[0] or RD_CDS) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_RRSIG, 1)[0] or RD_RRSIG) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_NSEC, 2)[0] or RD_NSEC) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_DNSKEY, 4)[0] or RD_DNSKEY) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_CDNSKEY, 4)[0] or RD_CDNSKEY) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_NSEC3, 6)[0] or RD_NSEC3) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_NSEC3PARAM, 4)[0] or RD_NSEC3PARAM) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_TLSA, 4)[0] or RD_TLSA) or _coconut.isinstance(rd, _coconut.unhandled_data_type(RD_CAA, 3)[0] or RD_CAA):  #147 (line in Coconut source)
                pass  #147 (line in Coconut source)
            else:  #147 (line in Coconut source)
                _coconut.match_must_be_total(rd)  #147 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, RD_A, 'RD_A', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, RD_AAAA, 'RD_AAAA', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, RD_NS, 'RD_NS', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, RD_CNAME, 'RD_CNAME', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, RD_PTR, 'RD_PTR', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, RD_DNAME, 'RD_DNAME', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, RD_NULL, 'RD_NULL', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, UnknownRData, 'UnknownRData', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, RD_MX, 'RD_MX', 2)  # type: _coconut_matched_fields  #157 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, RD_TXT, 'RD_TXT', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, RD_RP, 'RD_RP', 2)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, RD_SRV, 'RD_SRV', 4)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, RD_OPT, 'RD_OPT', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, RD_DS, 'RD_DS', 4)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, RD_CDS, 'RD_CDS', 4)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, RD_RRSIG, 'RD_RRSIG', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, RD_NSEC, 'RD_NSEC', 2)  # type: _coconut_matched_fields  #181 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, RD_DNSKEY, 'RD_DNSKEY', 4)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, RD_CDNSKEY, 'RD_CDNSKEY', 4)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, RD_NSEC3, 'RD_NSEC3', 6)  # type: _coconut_matched_fields  #185 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, RD_NSEC3PARAM, 'RD_NSEC3PARAM', 4)  # type: _coconut_matched_fields  #193 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, RD_TLSA, 'RD_TLSA', 4)  # type: _coconut_matched_fields  #196 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, RD_CAA, 'RD_CAA', 3)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        if (_coconut.isinstance(rd, RD_A) or _coconut.isinstance(rd, RD_AAAA)):  #149 (line in Coconut source)
            ip = _coconut_sentinel  #149 (line in Coconut source)
            return [ip.word.to_bytes(addrBits(ip) // 8, "big"),]  #149 (line in Coconut source)
        if (_coconut.isinstance(rd, RD_NS) or _coconut.isinstance(rd, RD_CNAME) or _coconut.isinstance(rd, RD_PTR) or _coconut.isinstance(rd, RD_DNAME)):  #151 (line in Coconut source)
            _coconut_case_name_0 = _coconut_sentinel  #150 (line in Coconut source)
            return [_Name(_coconut_case_name_0),]  #152 (line in Coconut source)
        if _coconut.isinstance(rd, RD_SOA) and _coconut.bool():  #153 (line in Coconut source)
            times = _coconut_sentinel  #153 (line in Coconut source)
            mname = _coconut.data_fields_tuple(_coconut.fields_of(RD_SOA)(rd))[0]  #153 (line in Coconut source)
            rname = _coconut.data_fields_tuple(_coconut.fields_of(RD_SOA)(rd))[1]  #153 (line in Coconut source)
            return [_Name(mname), _Name(rname, "@"), *map(_long, times)]  #154 (line in Coconut source)
        if (_coconut.isinstance(rd, RD_NULL) or _coconut.isinstance(rd, UnknownRData)):  #156 (line in Coconut source)
            _coconut_case_value_0 = _coconut_sentinel  #156 (line in Coconut source)
            return [_coconut_case_value_0,]  #156 (line in Coconut source)
        if _coconut.isinstance(rd, RD_MX):  #157 (line in Coconut source)
            preference = _coconut.data_fields_tuple(_coconut.fields_of(RD_MX)(rd))[0]  #157 (line in Coconut source)
            exchange = _coconut.data_fields_tuple(_coconut.fields_of(RD_MX)(rd))[1]  #157 (line in Coconut source)
            return [_word(preference), _Name(exchange)]  #157 (line in Coconut source)
        # (even no text at all is a string)
        if _coconut.isinstance(rd, RD_TXT):  #159 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(RD_TXT)(rd))[0]  #159 (line in Coconut source)
            return [_with_length(text[i:i + 255]) for i in range(0, max(1, len(text)), 255)]  #160 (line in Coconut source)
        if _coconut.isinstance(rd, RD_RP):  #162 (line in Coconut source)
            mailbox = _coconut.data_fields_tuple(_coconut.fields_of(RD_RP)(rd))[0]  #162 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(RD_RP)(rd))[1]  #162 (line in Coconut source)
            return [_Name(mailbox, "@"), _Name(_coconut_case_name_1)]  #162 (line in Coconut source)
        if _coconut.isinstance(rd, RD_SRV):  #163 (line in Coconut source)
            priority = _coconut.data_fields_tuple(_coconut.fields_of(RD_SRV)(rd))[0]  #163 (line in Coconut source)
            weight = _coconut.data_fields_tuple(_coconut.fields_of(RD_SRV)(rd))[1]  #163 (line in Coconut source)
            port = _coconut.data_fields_tuple(_coconut.fields_of(RD_SRV)(rd))[2]  #163 (line in Coconut source)
            target = _coconut.data_fields_tuple(_coconut.fields_of(RD_SRV)(rd))[3]  #163 (line in Coconut source)
            return [_word(priority), _word(weight), _word(port), _Name(target)]  #164 (line in Coconut source)
        if _coconut.isinstance(rd, RD_OPT):  #166 (line in Coconut source)
            options = _coconut.data_fields_tuple(_coconut.fields_of(RD_OPT)(rd))[0]  #166 (line in Coconut source)
            return list(map(_option, options))  #166 (line in Coconut source)
        if (_coconut.isinstance(rd, RD_DS) or _coconut.isinstance(rd, RD_CDS)):  #167 (line in Coconut source)
            _coconut_case_tag_0 = _coconut_case_a_0 = kind = digest = _coconut_sentinel  #167 (line in Coconut source)
            return [_word(_coconut_case_tag_0), _byte(_coconut_case_a_0), _byte(kind), digest]  #168 (line in Coconut source)
        if _coconut.isinstance(rd, RD_RRSIG):  #170 (line in Coconut source)
            sig = _coconut.data_fields_tuple(_coconut.fields_of(RD_RRSIG)(rd))[0]  #170 (line in Coconut source)
            return [_word(sig.rrsigType.fromTYPE),  #171 (line in Coconut source)
                _byte(sig.rrsigKeyAlg),  #172 (line in Coconut source)
                _byte(sig.rrsigNumLabels),  #173 (line in Coconut source)
                _long(sig.rrsigTTL),  #174 (line in Coconut source)
                _long(sig.rrsigExpiration),  #175 (line in Coconut source)
                _long(sig.rrsigInception),  #176 (line in Coconut source)
                _word(sig.rrsigKeyTag),  #177 (line in Coconut source)
                _Name(sig.rrsigZone),  #178 (line in Coconut source)
                sig.rrsigValue]  #179 (line in Coconut source)
        if _coconut.isinstance(rd, RD_NSEC):  #181 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(RD_NSEC)(rd))[0]  #181 (line in Coconut source)
            _coconut_case_types_0 = _coconut.data_fields_tuple(_coconut.fields_of(RD_NSEC)(rd))[1]  #181 (line in Coconut source)
            return [_Name(_coconut_case_name_2), _bitmap(_coconut_case_types_0)]  #181 (line in Coconut source)
        if (_coconut.isinstance(rd, RD_DNSKEY) or _coconut.isinstance(rd, RD_CDNSKEY)):  #182 (line in Coconut source)
            _coconut_case_f_0 = p = _coconut_case_a_1 = key = _coconut_sentinel  #182 (line in Coconut source)
            return [_word(_coconut_case_f_0), _byte(p), _byte(_coconut_case_a_1), key]  #183 (line in Coconut source)
        if _coconut.isinstance(rd, RD_NSEC3):  #185 (line in Coconut source)
            _coconut_case_a_2 = _coconut.data_fields_tuple(_coconut.fields_of(RD_NSEC3)(rd))[0]  #185 (line in Coconut source)
            _coconut_case_f_1 = _coconut.data_fields_tuple(_coconut.fields_of(RD_NSEC3)(rd))[1]  #185 (line in Coconut source)
            _coconut_case_n_0 = _coconut.data_fields_tuple(_coconut.fields_of(RD_NSEC3)(rd))[2]  #185 (line in Coconut source)
            _coconut_case_salt_0 = _coconut.data_fields_tuple(_coconut.fields_of(RD_NSEC3)(rd))[3]  #185 (line in Coconut source)
            _coconut_case_name_3 = _coconut.data_fields_tuple(_coconut.fields_of(RD_NSEC3)(rd))[4]  #185 (line in Coconut source)
            _coconut_case_types_1 = _coconut.data_fields_tuple(_coconut.fields_of(RD_NSEC3)(rd))[5]  #185 (line in Coconut source)
            return [_byte(_coconut_case_a_2),  #186 (line in Coconut source)
                _byte(_coconut_case_f_1),  #187 (line in Coconut source)
                _word(_coconut_case_n_0),  #188 (line in Coconut source)
                _with_length(_coconut_case_salt_0),  #189 (line in Coconut source)
                _with_length(_coconut_case_name_3),  #190 (line in Coconut source)
                _bitmap(_coconut_case_types_1)]  #191 (line in Coconut source)
        if _coconut.isinstance(rd, RD_NSEC3PARAM):  #193 (line in Coconut source)
            _coconut_case_a_3 = _coconut.data_fields_tuple(_coconut.fields_of(RD_NSEC3PARAM)(rd))[0]  #193 (line in Coconut source)
            _coconut_case_f_2 = _coconut.data_fields_tuple(_coconut.fields_of(RD_NSEC3PARAM)(rd))[1]  #193 (line in Coconut source)
            _coconut_case_n_1 = _coconut.data_fields_tuple(_coconut.fields_of(RD_NSEC3PARAM)(rd))[2]  #193 (line in Coconut source)
            _coconut_case_salt_1 = _coconut.data_fields_tuple(_coconut.fields_of(RD_NSEC3PARAM)(rd))[3]  #193 (line in Coconut source)
            return [_byte(_coconut_case_a_3), _byte(_coconut_case_f_2), _word(_coconut_case_n_1), _with_length(_coconut_case_salt_1)]  #194 (line in Coconut source)
        if _coconut.isinstance(rd, RD_TLSA):  #196 (line in Coconut source)
            usage = _coconut.data_fields_tuple(_coconut.fields_of(RD_TLSA)(rd))[0]  #196 (line in Coconut source)
            selector = _coconut.data_fields_tuple(_coconut.fields_of(RD_TLSA)(rd))[1]  #196 (line in Coconut source)
            matching = _coconut.data_fields_tuple(_coconut.fields_of(RD_TLSA)(rd))[2]  #196 (line in Coconut source)
            association = _coconut.data_fields_tuple(_coconut.fields_of(RD_TLSA)(rd))[3]  #196 (line in Coconut source)
            return [_byte(usage), _byte(selector), _byte(matching), association]  #197 (line in Coconut source)
        if _coconut.isinstance(rd, RD_CAA):  #199 (line in Coconut source)
            flags = _coconut.data_fields_tuple(_coconut.fields_of(RD_CAA)(rd))[0]  #199 (line in Coconut source)
            _coconut_case_tag_1 = _coconut.data_fields_tuple(_coconut.fields_of(RD_CAA)(rd))[1]  #199 (line in Coconut source)
            _coconut_case_value_1 = _coconut.data_fields_tuple(_coconut.fields_of(RD_CAA)(rd))[2]  #199 (line in Coconut source)
            return [_byte(flags), _with_length(_coconut_case_tag_1.original), _coconut_case_value_1]  #199 (line in Coconut source)


        raise _coconut.NotImplementedError  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    @_coconut_match_params('1 rd', {"rd": 'RData', "return": 'T.List[_Piece]'})  #147 (line in Coconut source)
    def _rdata(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        if not _coconut_match_check_2:  #149 (line in Coconut source)
            if _coconut_match_args_len == 1:  #149 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_2 = True  #149 (line in Coconut source)
            if _coconut_match_check_2:  #149 (line in Coconut source)
                _coconut_match_check_2 = False  #149 (line in Coconut source)
                if not _coconut_match_check_2:  #149 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, RD_A if TYPE_CHECKING or _coconut_type(RD_A) is _coconut_type else _coconut_checkable(RD_A)):  #149 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, RD_A, 'RD_A', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #149 (line in Coconut source)
                            _coconut_match_set_name_ip = _coconut_match_temp_20[0]  #149 (line in Coconut source)
                            _coconut_match_check_2 = True  #149 (line in Coconut source)
                    if _coconut_match_check_2:  #149 (line in Coconut source)
                        ip = _coconut_match_set_name_ip  #149 (line in Coconut source)

                if not _coconut_match_check_2:  #149 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_19  #149 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, RD_AAAA if TYPE_CHECKING or _coconut_type(RD_AAAA) is _coconut_type else _coconut_checkable(RD_AAAA)):  #149 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, RD_AAAA, 'RD_AAAA', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #149 (line in Coconut source)
                            _coconut_match_set_name_ip = _coconut_match_temp_22[0]  #149 (line in Coconut source)
                            _coconut_match_check_2 = True  #149 (line in Coconut source)
                    if _coconut_match_check_2:  #149 (line in Coconut source)
                        ip = _coconut_match_set_name_ip  #149 (line in Coconut source)

            if _coconut_match_check_2:  #149 (line in Coconut source)

                return [ip.word.to_bytes(addrBits(ip) // 8, "big"),]  #149 (line in Coconut source)

        if not _coconut_match_check_2:  #150 (line in Coconut source)
            if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_2 = True  #150 (line in Coconut source)
            if _coconut_match_check_2:  #150 (line in Coconut source)
                _coconut_match_check_2 = False  #150 (line in Coconut source)
                if not _coconut_match_check_2:  #150 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, RD_NS if TYPE_CHECKING or _coconut_type(  #150 (line in Coconut source)
                        RD_NS) is _coconut_type else _coconut_checkable(RD_NS)):  #151 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, RD_NS, 'RD_NS', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #150 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_24[0]  #150 (line in Coconut source)
                            _coconut_match_check_2 = True  #150 (line in Coconut source)
                    if _coconut_match_check_2:  #150 (line in Coconut source)
                        name = _coconut_match_set_name_name  #150 (line in Coconut source)

                if not _coconut_match_check_2:  #150 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_23  #150 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, RD_CNAME if TYPE_CHECKING or _coconut_type(RD_CNAME) is _coconut_type else _coconut_checkable(RD_CNAME)):  #150 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, RD_CNAME, 'RD_CNAME', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #150 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_26[0]  #150 (line in Coconut source)
                            _coconut_match_check_2 = True  #150 (line in Coconut source)
                    if _coconut_match_check_2:  #150 (line in Coconut source)
                        name = _coconut_match_set_name_name  #150 (line in Coconut source)

                if not _coconut_match_check_2:  #150 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_23  #150 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, RD_PTR if TYPE_CHECKING or _coconut_type(RD_PTR) is _coconut_type else _coconut_checkable(RD_PTR)):  #150 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, RD_PTR, 'RD_PTR', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #150 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_28[0]  #150 (line in Coconut source)
                            _coconut_match_check_2 = True  #150 (line in Coconut source)
                    if _coconut_match_check_2:  #150 (line in Coconut source)
                        name = _coconut_match_set_name_name  #150 (line in Coconut source)

                if not _coconut_match_check_2:  #150 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_23  #150 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, RD_DNAME if TYPE_CHECKING or _coconut_type(RD_DNAME) is _coconut_type else _coconut_checkable(RD_DNAME)):  #150 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, RD_DNAME, 'RD_DNAME', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #150 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_30[0]  #150 (line in Coconut source)
                            _coconut_match_check_2 = True  #150 (line in Coconut source)
                    if _coconut_match_check_2:  #150 (line in Coconut source)
                        name = _coconut_match_set_name_name  #150 (line in Coconut source)

            if _coconut_match_check_2:  #150 (line in Coconut source)

                return [_Name(name),]  #152 (line in Coconut source)

        if not _coconut_match_check_2:  #153 (line in Coconut source)
            if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, RD_SOA if TYPE_CHECKING or _coconut_type(RD_SOA) is _coconut_type else _coconut_checkable(RD_SOA)):  #153 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, RD_SOA, 'RD_SOA', 2, star=True)  #153 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #153 (line in Coconut source)
                        _coconut_match_set_name_mname = _coconut_match_temp_32[0]  #153 (line in Coconut source)
                        _coconut_match_set_name_rname = _coconut_match_temp_32[1]  #153 (line in Coconut source)
                        _coconut_match_set_name_times = _coconut_match_temp_32[2:]  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_2 = True  #153 (line in Coconut source)
            if _coconut_match_check_2:  #153 (line in Coconut source)
                mname = _coconut_match_set_name_mname  #153 (line in Coconut source)
                rname = _coconut_match_set_name_rname  #153 (line in Coconut source)
                times = _coconut_match_set_name_times  #153 (line in Coconut source)

                return [_Name(mname), _Name(rname, "@"), *map(_long, times)]  #154 (line in Coconut source)

        if not _coconut_match_check_2:  #156 (line in Coconut source)
            if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #156 (line in Coconut source)
                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                    _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                _coconut_match_check_2 = False  #156 (line in Coconut source)
                if not _coconut_match_check_2:  #156 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, RD_NULL if TYPE_CHECKING or _coconut_type(RD_NULL) is _coconut_type else _coconut_checkable(RD_NULL)):  #156 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, RD_NULL, 'RD_NULL', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #156 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_34[0]  #156 (line in Coconut source)
                            _coconut_match_check_2 = True  #156 (line in Coconut source)
                    if _coconut_match_check_2:  #156 (line in Coconut source)
                        value = _coconut_match_set_name_value  #156 (line in Coconut source)

                if not _coconut_match_check_2:  #156 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_33  #156 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, UnknownRData if TYPE_CHECKING or _coconut_type(UnknownRData) is _coconut_type else _coconut_checkable(UnknownRData)):  #156 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, UnknownRData, 'UnknownRData', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #156 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_36[0]  #156 (line in Coconut source)
                            _coconut_match_check_2 = True  #156 (line in Coconut source)
                    if _coconut_match_check_2:  #156 (line in Coconut source)
                        value = _coconut_match_set_name_value  #156 (line in Coconut source)

            if _coconut_match_check_2:  #156 (line in Coconut source)

                return [value,]  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #157 (line in Coconut source)
            if _coconut_match_args_len == 1:  #157 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, RD_MX if TYPE_CHECKING or _coconut_type(RD_MX) is _coconut_type else _coconut_checkable(RD_MX)):  #157 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, RD_MX, 'RD_MX', 2)  # type: _coconut_matched_fields  #157 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #157 (line in Coconut source)
                        _coconut_match_set_name_preference = _coconut_match_temp_38[0]  #157 (line in Coconut source)
                        _coconut_match_set_name_exchange = _coconut_match_temp_38[1]  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_2 = True  #157 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #157 (line in Coconut source)
                        _coconut_match_check_2 = None  #157 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_37, RD_MX, 'RD_MX', 2, ())  #157 (line in Coconut source)
            if _coconut_match_check_2:  #157 (line in Coconut source)
                preference = _coconut_match_set_name_preference  #157 (line in Coconut source)
                exchange = _coconut_match_set_name_exchange  #157 (line in Coconut source)

                return [_word(preference), _Name(exchange)]  #157 (line in Coconut source)


        if not _coconut_match_check_2:  #159 (line in Coconut source)
            if _coconut_match_args_len == 1:  #159 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, RD_TXT if TYPE_CHECKING or _coconut_type(RD_TXT) is _coconut_type else _coconut_checkable(RD_TXT)):  #159 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, RD_TXT, 'RD_TXT', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #159 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_40[0]  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_2 = True  #159 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #159 (line in Coconut source)
                        _coconut_match_check_2 = None  #159 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_39, RD_TXT, 'RD_TXT', 1, ())  #159 (line in Coconut source)
            if _coconut_match_check_2:  #159 (line in Coconut source)
                text = _coconut_match_set_name_text  #159 (line in Coconut source)

                return [_with_length(text[i:i + 255]) for i in range(0, max(1, len(text)), 255)]  #160 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, RD_RP if TYPE_CHECKING or _coconut_type(RD_RP) is _coconut_type else _coconut_checkable(RD_RP)):  #162 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, RD_RP, 'RD_RP', 2)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_mailbox = _coconut_match_temp_42[0]  #162 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_42[1]  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_2 = True  #162 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #162 (line in Coconut source)
                        _coconut_match_check_2 = None  #162 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_41, RD_RP, 'RD_RP', 2, ())  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)
                mailbox = _coconut_match_set_name_mailbox  #162 (line in Coconut source)
                name = _coconut_match_set_name_name  #162 (line in Coconut source)

                return [_Name(mailbox, "@"), _Name(name)]  #162 (line in Coconut source)

        if not _coconut_match_check_2:  #163 (line in Coconut source)
            if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, RD_SRV if TYPE_CHECKING or _coconut_type(RD_SRV) is _coconut_type else _coconut_checkable(RD_SRV)):  #163 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, RD_SRV, 'RD_SRV', 4)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #163 (line in Coconut source)
                        _coconut_match_set_name_priority = _coconut_match_temp_44[0]  #163 (line in Coconut source)
                        _coconut_match_set_name_weight = _coconut_match_temp_44[1]  #163 (line in Coconut source)
                        _coconut_match_set_name_port = _coconut_match_temp_44[2]  #163 (line in Coconut source)
                        _coconut_match_set_name_target = _coconut_match_temp_44[3]  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_2 = True  #163 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #163 (line in Coconut source)
                        _coconut_match_check_2 = None  #163 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_43, RD_SRV, 'RD_SRV', 4, ())  #163 (line in Coconut source)
            if _coconut_match_check_2:  #163 (line in Coconut source)
                priority = _coconut_match_set_name_priority  #163 (line in Coconut source)
                weight = _coconut_match_set_name_weight  #163 (line in Coconut source)
                port = _coconut_match_set_name_port  #163 (line in Coconut source)
                target = _coconut_match_set_name_target  #163 (line in Coconut source)

                return [_word(priority), _word(weight), _word(port), _Name(target)]  #164 (line in Coconut source)

        if not _coconut_match_check_2:  #166 (line in Coconut source)
            if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, RD_OPT if TYPE_CHECKING or _coconut_type(RD_OPT) is _coconut_type else _coconut_checkable(RD_OPT)):  #166 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, RD_OPT, 'RD_OPT', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #166 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_46[0]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_2 = True  #166 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #166 (line in Coconut source)
                        _coconut_match_check_2 = None  #166 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_45, RD_OPT, 'RD_OPT', 1, ())  #166 (line in Coconut source)
            if _coconut_match_check_2:  #166 (line in Coconut source)
                options = _coconut_match_set_name_options  #166 (line in Coconut source)

                return _coconut_tail_call_of(list)(map(_option, options))  #166 (line in Coconut source)

        if not _coconut_match_check_2:  #167 (line in Coconut source)
            if _coconut_match_args_len == 1:  #167 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_2 = True  #167 (line in Coconut source)
            if _coconut_match_check_2:  #167 (line in Coconut source)
                _coconut_match_check_2 = False  #167 (line in Coconut source)
                if not _coconut_match_check_2:  #167 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, RD_DS if TYPE_CHECKING or _coconut_type(RD_DS) is _coconut_type else _coconut_checkable(RD_DS)):  #167 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, RD_DS, 'RD_DS', 4)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #167 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_48[0]  #167 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_48[1]  #167 (line in Coconut source)
                            _coconut_match_set_name_kind = _coconut_match_temp_48[2]  #167 (line in Coconut source)
                            _coconut_match_set_name_digest = _coconut_match_temp_48[3]  #167 (line in Coconut source)
                            _coconut_match_check_2 = True  #167 (line in Coconut source)
                    if _coconut_match_check_2:  #167 (line in Coconut source)
                        tag = _coconut_match_set_name_tag  #167 (line in Coconut source)
                        a = _coconut_match_set_name_a  #167 (line in Coconut source)
                        kind = _coconut_match_set_name_kind  #167 (line in Coconut source)
                        digest = _coconut_match_set_name_digest  #167 (line in Coconut source)

                if not _coconut_match_check_2:  #167 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_47  #167 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_49, RD_CDS if TYPE_CHECKING or _coconut_type(RD_CDS) is _coconut_type else _coconut_checkable(RD_CDS)):  #167 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, RD_CDS, 'RD_CDS', 4)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                        if _coconut_match_temp_50 is not None:  #167 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_50[0]  #167 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_50[1]  #167 (line in Coconut source)
                            _coconut_match_set_name_kind = _coconut_match_temp_50[2]  #167 (line in Coconut source)
                            _coconut_match_set_name_digest = _coconut_match_temp_50[3]  #167 (line in Coconut source)
                            _coconut_match_check_2 = True  #167 (line in Coconut source)
                    if _coconut_match_check_2:  #167 (line in Coconut source)
                        tag = _coconut_match_set_name_tag  #167 (line in Coconut source)
                        a = _coconut_match_set_name_a  #167 (line in Coconut source)
                        kind = _coconut_match_set_name_kind  #167 (line in Coconut source)
                        digest = _coconut_match_set_name_digest  #167 (line in Coconut source)

            if _coconut_match_check_2:  #167 (line in Coconut source)

                return [_word(tag), _byte(a), _byte(kind), digest]  #168 (line in Coconut source)

        if not _coconut_match_check_2:  #170 (line in Coconut source)
            if _coconut_match_args_len == 1:  #170 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, RD_RRSIG if TYPE_CHECKING or _coconut_type(RD_RRSIG) is _coconut_type else _coconut_checkable(RD_RRSIG)):  #170 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, RD_RRSIG, 'RD_RRSIG', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #170 (line in Coconut source)
                        _coconut_match_set_name_sig = _coconut_match_temp_52[0]  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_2 = True  #170 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #170 (line in Coconut source)
                        _coconut_match_check_2 = None  #170 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_51, RD_RRSIG, 'RD_RRSIG', 1, ())  #170 (line in Coconut source)
            if _coconut_match_check_2:  #170 (line in Coconut source)
                sig = _coconut_match_set_name_sig  #170 (line in Coconut source)

                return [_word(sig.rrsigType.fromTYPE),  #171 (line in Coconut source)
                    _byte(sig.rrsigKeyAlg),  #172 (line in Coconut source)
                    _byte(sig.rrsigNumLabels),  #173 (line in Coconut source)
                    _long(sig.rrsigTTL),  #174 (line in Coconut source)
                    _long(sig.rrsigExpiration),  #175 (line in Coconut source)
                    _long(sig.rrsigInception),  #176 (line in Coconut source)
                    _word(sig.rrsigKeyTag),  #177 (line in Coconut source)
                    _Name(sig.rrsigZone),  #178 (line in Coconut source)
                    sig.rrsigValue]  #179 (line in Coconut source)

        if not _coconut_match_check_2:  #181 (line in Coconut source)
            if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #181 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, RD_NSEC if TYPE_CHECKING or _coconut_type(RD_NSEC) is _coconut_type else _coconut_checkable(RD_NSEC)):  #181 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, RD_NSEC, 'RD_NSEC', 2)  # type: _coconut_matched_fields  #181 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #181 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_54[0]  #181 (line in Coconut source)
                        _coconut_match_set_name_types = _coconut_match_temp_54[1]  #181 (line in Coconut source)
                        if not _coconut_match_kwargs:  #181 (line in Coconut source)
                            _coconut_match_check_2 = True  #181 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_54 is None:  #181 (line in Coconut source)
                        _coconut_match_check_2 = None  #181 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_53, RD_NSEC, 'RD_NSEC', 2, ())  #181 (line in Coconut source)
            if _coconut_match_check_2:  #181 (line in Coconut source)
                name = _coconut_match_set_name_name  #181 (line in Coconut source)
                types = _coconut_match_set_name_types  #181 (line in Coconut source)

                return [_Name(name), _bitmap(types)]  #181 (line in Coconut source)

        if not _coconut_match_check_2:  #182 (line in Coconut source)
            if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_2 = True  #182 (line in Coconut source)
            if _coconut_match_check_2:  #182 (line in Coconut source)
                _coconut_match_check_2 = False  #182 (line in Coconut source)
                if not _coconut_match_check_2:  #182 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_55, RD_DNSKEY if TYPE_CHECKING or _coconut_type(RD_DNSKEY) is _coconut_type else _coconut_checkable(RD_DNSKEY)):  #182 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_55, RD_DNSKEY, 'RD_DNSKEY', 4)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                        if _coconut_match_temp_56 is not None:  #182 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_56[0]  #182 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_56[1]  #182 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_56[2]  #182 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_56[3]  #182 (line in Coconut source)
                            _coconut_match_check_2 = True  #182 (line in Coconut source)
                    if _coconut_match_check_2:  #182 (line in Coconut source)
                        f = _coconut_match_set_name_f  #182 (line in Coconut source)
                        p = _coconut_match_set_name_p  #182 (line in Coconut source)
                        a = _coconut_match_set_name_a  #182 (line in Coconut source)
                        key = _coconut_match_set_name_key  #182 (line in Coconut source)

                if not _coconut_match_check_2:  #182 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_55  #182 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_57, RD_CDNSKEY if TYPE_CHECKING or _coconut_type(RD_CDNSKEY) is _coconut_type else _coconut_checkable(RD_CDNSKEY)):  #182 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, RD_CDNSKEY, 'RD_CDNSKEY', 4)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                        if _coconut_match_temp_58 is not None:  #182 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_58[0]  #182 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_58[1]  #182 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_58[2]  #182 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_58[3]  #182 (line in Coconut source)
                            _coconut_match_check_2 = True  #182 (line in Coconut source)
                    if _coconut_match_check_2:  #182 (line in Coconut source)
                        f = _coconut_match_set_name_f  #182 (line in Coconut source)
                        p = _coconut_match_set_name_p  #182 (line in Coconut source)
                        a = _coconut_match_set_name_a  #182 (line in Coconut source)
                        key = _coconut_match_set_name_key  #182 (line in Coconut source)

            if _coconut_match_check_2:  #182 (line in Coconut source)

                return [_word(f), _byte(p), _byte(a), key]  #183 (line in Coconut source)

        if not _coconut_match_check_2:  #185 (line in Coconut source)
            if _coconut_match_args_len == 1:  #185 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, RD_NSEC3 if TYPE_CHECKING or _coconut_type(RD_NSEC3) is _coconut_type else _coconut_checkable(RD_NSEC3)):  #185 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_59, RD_NSEC3, 'RD_NSEC3', 6)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #185 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_60[0]  #185 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_60[1]  #185 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_60[2]  #185 (line in Coconut source)
                        _coconut_match_set_name_salt = _coconut_match_temp_60[3]  #185 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_60[4]  #185 (line in Coconut source)
                        _coconut_match_set_name_types = _coconut_match_temp_60[5]  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_2 = True  #185 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_60 is None:  #185 (line in Coconut source)
                        _coconut_match_check_2 = None  #185 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_59, RD_NSEC3, 'RD_NSEC3', 6, ())  #185 (line in Coconut source)
            if _coconut_match_check_2:  #185 (line in Coconut source)
                a = _coconut_match_set_name_a  #185 (line in Coconut source)
                f = _coconut_match_set_name_f  #185 (line in Coconut source)
                n = _coconut_match_set_name_n  #185 (line in Coconut source)
                salt = _coconut_match_set_name_salt  #185 (line in Coconut source)
                name = _coconut_match_set_name_name  #185 (line in Coconut source)
                types = _coconut_match_set_name_types  #185 (line in Coconut source)

                return [_byte(a),  #186 (line in Coconut source)
                    _byte(f),  #187 (line in Coconut source)
                    _word(n),  #188 (line in Coconut source)
                    _with_length(salt),  #189 (line in Coconut source)
                    _with_length(name),  #190 (line in Coconut source)
                    _bitmap(types)]  #191 (line in Coconut source)

        if not _coconut_match_check_2:  #193 (line in Coconut source)
            if _coconut_match_args_len == 1:  #193 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, RD_NSEC3PARAM if TYPE_CHECKING or _coconut_type(RD_NSEC3PARAM) is _coconut_type else _coconut_checkable(RD_NSEC3PARAM)):  #193 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_61, RD_NSEC3PARAM, 'RD_NSEC3PARAM', 4)  # type: _coconut_matched_fields  #193 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #193 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_62[0]  #193 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_62[1]  #193 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_62[2]  #193 (line in Coconut source)
                        _coconut_match_set_name_salt = _coconut_match_temp_62[3]  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_2 = True  #193 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_62 is None:  #193 (line in Coconut source)
                        _coconut_match_check_2 = None  #193 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_61, RD_NSEC3PARAM, 'RD_NSEC3PARAM', 4, ())  #193 (line in Coconut source)
            if _coconut_match_check_2:  #193 (line in Coconut source)
                a = _coconut_match_set_name_a  #193 (line in Coconut source)
                f = _coconut_match_set_name_f  #193 (line in Coconut source)
                n = _coconut_match_set_name_n  #193 (line in Coconut source)
                salt = _coconut_match_set_name_salt  #193 (line in Coconut source)

                return [_byte(a), _byte(f), _word(n), _with_length(salt)]  #194 (line in Coconut source)

        if not _coconut_match_check_2:  #196 (line in Coconut source)
            if _coconut_match_args_len == 1:  #196 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, RD_TLSA if TYPE_CHECKING or _coconut_type(RD_TLSA) is _coconut_type else _coconut_checkable(RD_TLSA)):  #196 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_63, RD_TLSA, 'RD_TLSA', 4)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                    if _coconut_match_temp_64 is not None:  #196 (line in Coconut source)
                        _coconut_match_set_name_usage = _coconut_match_temp_64[0]  #196 (line in Coconut source)
                        _coconut_match_set_name_selector = _coconut_match_temp_64[1]  #196 (line in Coconut source)
                        _coconut_match_set_name_matching = _coconut_match_temp_64[2]  #196 (line in Coconut source)
                        _coconut_match_set_name_association = _coconut_match_temp_64[3]  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_2 = True  #196 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_64 is None:  #196 (line in Coconut source)
                        _coconut_match_check_2 = None  #196 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_63, RD_TLSA, 'RD_TLSA', 4, ())  #196 (line in Coconut source)
            if _coconut_match_check_2:  #196 (line in Coconut source)
                usage = _coconut_match_set_name_usage  #196 (line in Coconut source)
                selector = _coconut_match_set_name_selector  #196 (line in Coconut source)
                matching = _coconut_match_set_name_matching  #196 (line in Coconut source)
                association = _coconut_match_set_name_association  #196 (line in Coconut source)

                return [_byte(usage), _byte(selector), _byte(matching), association]  #197 (line in Coconut source)

        if not _coconut_match_check_2:  #199 (line in Coconut source)
            if _coconut_match_args_len == 1:  #199 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, RD_CAA if TYPE_CHECKING or _coconut_type(RD_CAA) is _coconut_type else _coconut_checkable(RD_CAA)):  #199 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_65, RD_CAA, 'RD_CAA', 3)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #199 (line in Coconut source)
                        _coconut_match_set_name_flags = _coconut_match_temp_66[0]  #199 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_66[1]  #199 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_66[2]  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_2 = True  #199 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_66 is None:  #199 (line in Coconut source)
                        _coconut_match_check_2 = None  #199 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_65, RD_CAA, 'RD_CAA', 3, ())  #199 (line in Coconut source)
            if _coconut_match_check_2:  #199 (line in Coconut source)
                flags = _coconut_match_set_name_flags  #199 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #199 (line in Coconut source)
                value = _coconut_match_set_name_value  #199 (line in Coconut source)

                return [_byte(flags), _with_length(tag.original), value]  #199 (line in Coconut source)



        if not _coconut_match_check_2:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _rdata', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #147 (line in Coconut source)




def _bitmap(types: _coconut.typing.Sequence[TYPE]) -> bytes:  #202 (line in Coconut source)
    _coconut_where_numbers_0 = list(map(((lambda _coconut_obj: _coconut_obj.fromTYPE) if TYPE_CHECKING else _coconut.operator.attrgetter("fromTYPE")), types))  #206 (line in Coconut source)


    return b"".join(  #202 (line in Coconut source)
        (_byte(window) + _with_length(_bits({n & 0xff for n in _coconut_where_numbers_0 if n >> 8 == window}))  #203 (line in Coconut source)
        for window in sorted({n >> 8 for n in _coconut_where_numbers_0})))  #204 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bitmap)  #202 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _bits(places: T.Set[int]) -> bytes:  #209 (line in Coconut source)
    _coconut_where_size_0 = max(places) // 8 + 1  #212 (line in Coconut source)


    return _coconut_tail_call_of(sum((1 << 8 * _coconut_where_size_0 - 1 - place for place in places)).to_bytes)(_coconut_where_size_0, "big")  #210 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bits)  #209 (line in Coconut source)


def _option(option: OData) -> bytes:  #215 (line in Coconut source)
    _coconut_where_value_0 = _option_value(option)  #218 (line in Coconut source)


    return (_word(odataToOptCode(option).fromOptCode) + _word(len(_coconut_where_value_0)) + _coconut_where_value_0)  #216 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option)  #215 (line in Coconut source)


if TYPE_CHECKING:  #221 (line in Coconut source)
    @_coconut_tco  #221 (line in Coconut source)
    def _option_value(option: OData) -> bytes:  #221 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #221 (line in Coconut source)
            if _coconut.isinstance(option, _coconut.unhandled_data_type(OD_NSID, 1)[0] or OD_NSID) or _coconut.isinstance(option, _coconut.unhandled_data_type(UnknownOData, 2)[0] or UnknownOData) or _coconut.isinstance(option, _coconut.unhandled_data_type(OD_DAU, 1)[0] or OD_DAU) or _coconut.isinstance(option, _coconut.unhandled_data_type(OD_DHU, 1)[0] or OD_DHU) or _coconut.isinstance(option, _coconut.unhandled_data_type(OD_N3U, 1)[0] or OD_N3U) or _coconut.isinstance(option, _coconut.unhandled_data_type(OD_ClientSubnet, 3)[0] or OD_ClientSubnet) or _coconut.isinstance(option, _coconut.unhandled_data_type(OD_ECSgeneric, 4)[0] or OD_ECSgeneric):  #221 (line in Coconut source)
                pass  #221 (line in Coconut source)
            else:  #221 (line in Coconut source)
                _coconut.match_must_be_total(option)  #221 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, OD_NSID, 'OD_NSID', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, UnknownOData, 'UnknownOData', 2)  # type: _coconut_matched_fields  #223 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, OD_DAU, 'OD_DAU', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, OD_DHU, 'OD_DHU', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, OD_N3U, 'OD_N3U', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, OD_ClientSubnet, 'OD_ClientSubnet', 3)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, OD_ECSgeneric, 'OD_ECSgeneric', 4)  # type: _coconut_matched_fields  #231 (line in Coconut source)
        if (_coconut.isinstance(option, OD_NSID) or _coconut.isinstance(option, UnknownOData)):  #223 (line in Coconut source)
            value = _coconut_sentinel  #223 (line in Coconut source)
            return value  #223 (line in Coconut source)
        if (_coconut.isinstance(option, OD_DAU) or _coconut.isinstance(option, OD_DHU) or _coconut.isinstance(option, OD_N3U)):  #224 (line in Coconut source)
            numbers = _coconut_sentinel  #224 (line in Coconut source)
            return bytes(numbers)  #224 (line in Coconut source)
        if _coconut.isinstance(option, OD_ClientSubnet):  #225 (line in Coconut source)
            _coconut_case_src_0 = _coconut.data_fields_tuple(_coconut.fields_of(OD_ClientSubnet)(option))[0]  #225 (line in Coconut source)
            _coconut_case_scp_0 = _coconut.data_fields_tuple(_coconut.fields_of(OD_ClientSubnet)(option))[1]  #225 (line in Coconut source)
            ip = _coconut.data_fields_tuple(_coconut.fields_of(OD_ClientSubnet)(option))[2]  #225 (line in Coconut source)
            _coconut_where_subnet_0: T.Any = makeAddrRange(ip, _coconut_case_src_0).addr  #230 (line in Coconut source)
            return (_word(1 if (isinstance)(ip, IPv4) else 2)  #226 (line in Coconut source)
                + bytes([_coconut_case_src_0, _coconut_case_scp_0]) +  #227 (line in Coconut source)
                _coconut_where_subnet_0.word.to_bytes(addrBits(ip) // 8, "big")[:(_coconut_case_src_0 + 7) // 8])  #228 (line in Coconut source)

        if _coconut.isinstance(option, OD_ECSgeneric):  #231 (line in Coconut source)
            family = _coconut.data_fields_tuple(_coconut.fields_of(OD_ECSgeneric)(option))[0]  #231 (line in Coconut source)
            _coconut_case_src_1 = _coconut.data_fields_tuple(_coconut.fields_of(OD_ECSgeneric)(option))[1]  #231 (line in Coconut source)
            _coconut_case_scp_1 = _coconut.data_fields_tuple(_coconut.fields_of(OD_ECSgeneric)(option))[2]  #231 (line in Coconut source)
            address = _coconut.data_fields_tuple(_coconut.fields_of(OD_ECSgeneric)(option))[3]  #231 (line in Coconut source)
            return (_word(family) + bytes([_coconut_case_src_1, _coconut_case_scp_1]) + address)  #232 (line in Coconut source)


        raise _coconut.NotImplementedError  #221 (line in Coconut source)
else:  #221 (line in Coconut source)
    @_coconut_tco  #221 (line in Coconut source)
    @_coconut_match_params('1 option', {"option": 'OData', "return": 'bytes'})  #221 (line in Coconut source)
    def _option_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #221 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #221 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #221 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #221 (line in Coconut source)
        if not _coconut_match_check_3:  #223 (line in Coconut source)
            if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_3 = True  #223 (line in Coconut source)
            if _coconut_match_check_3:  #223 (line in Coconut source)
                _coconut_match_check_3 = False  #223 (line in Coconut source)
                if not _coconut_match_check_3:  #223 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_67, OD_NSID if TYPE_CHECKING or _coconut_type(OD_NSID) is _coconut_type else _coconut_checkable(OD_NSID)):  #223 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_67, OD_NSID, 'OD_NSID', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
                        if _coconut_match_temp_68 is not None:  #223 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_68[0]  #223 (line in Coconut source)
                            _coconut_match_check_3 = True  #223 (line in Coconut source)
                    if _coconut_match_check_3:  #223 (line in Coconut source)
                        value = _coconut_match_set_name_value  #223 (line in Coconut source)

                if not _coconut_match_check_3:  #223 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_temp_67  #223 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_69, UnknownOData if TYPE_CHECKING or _coconut_type(UnknownOData) is _coconut_type else _coconut_checkable(UnknownOData)):  #223 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_69, UnknownOData, 'UnknownOData', 2)  # type: _coconut_matched_fields  #223 (line in Coconut source)
                        if _coconut_match_temp_70 is not None:  #223 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_70[1]  #223 (line in Coconut source)
                            _coconut_match_check_3 = True  #223 (line in Coconut source)
                    if _coconut_match_check_3:  #223 (line in Coconut source)
                        value = _coconut_match_set_name_value  #223 (line in Coconut source)

            if _coconut_match_check_3:  #223 (line in Coconut source)

                return value  #223 (line in Coconut source)

        if not _coconut_match_check_3:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0]  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_3 = True  #224 (line in Coconut source)
            if _coconut_match_check_3:  #224 (line in Coconut source)
                _coconut_match_check_3 = False  #224 (line in Coconut source)
                if not _coconut_match_check_3:  #224 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, OD_DAU if TYPE_CHECKING or _coconut_type(OD_DAU) is _coconut_type else _coconut_checkable(OD_DAU)):  #224 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_71, OD_DAU, 'OD_DAU', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #224 (line in Coconut source)
                            _coconut_match_set_name_numbers = _coconut_match_temp_72[0]  #224 (line in Coconut source)
                            _coconut_match_check_3 = True  #224 (line in Coconut source)
                    if _coconut_match_check_3:  #224 (line in Coconut source)
                        numbers = _coconut_match_set_name_numbers  #224 (line in Coconut source)

                if not _coconut_match_check_3:  #224 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_temp_71  #224 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, OD_DHU if TYPE_CHECKING or _coconut_type(OD_DHU) is _coconut_type else _coconut_checkable(OD_DHU)):  #224 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_fields(_coconut_match_temp_73, OD_DHU, 'OD_DHU', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                        if _coconut_match_temp_74 is not None:  #224 (line in Coconut source)
                            _coconut_match_set_name_numbers = _coconut_match_temp_74[0]  #224 (line in Coconut source)
                            _coconut_match_check_3 = True  #224 (line in Coconut source)
                    if _coconut_match_check_3:  #224 (line in Coconut source)
                        numbers = _coconut_match_set_name_numbers  #224 (line in Coconut source)

                if not _coconut_match_check_3:  #224 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_temp_71  #224 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_75, OD_N3U if TYPE_CHECKING or _coconut_type(OD_N3U) is _coconut_type else _coconut_checkable(OD_N3U)):  #224 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_temp_75, OD_N3U, 'OD_N3U', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                        if _coconut_match_temp_76 is not None:  #224 (line in Coconut source)
                            _coconut_match_set_name_numbers = _coconut_match_temp_76[0]  #224 (line in Coconut source)
                            _coconut_match_check_3 = True  #224 (line in Coconut source)
                    if _coconut_match_check_3:  #224 (line in Coconut source)
                        numbers = _coconut_match_set_name_numbers  #224 (line in Coconut source)

            if _coconut_match_check_3:  #224 (line in Coconut source)

                return _coconut_tail_call_of(bytes)(numbers)  #224 (line in Coconut source)

        if not _coconut_match_check_3:  #225 (line in Coconut source)
            if _coconut_match_args_len == 1:  #225 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, OD_ClientSubnet if TYPE_CHECKING or _coconut_type(OD_ClientSubnet) is _coconut_type else _coconut_checkable(OD_ClientSubnet)):  #225 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_fields(_coconut_match_temp_77, OD_ClientSubnet, 'OD_ClientSubnet', 3)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #225 (line in Coconut source)
                        _coconut_match_set_name_src = _coconut_match_temp_78[0]  #225 (line in Coconut source)
                        _coconut_match_set_name_scp = _coconut_match_temp_78[1]  #225 (line in Coconut source)
                        _coconut_match_set_name_ip = _coconut_match_temp_78[2]  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_3 = True  #225 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_78 is None:  #225 (line in Coconut source)
                        _coconut_match_check_3 = None  #225 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_77, OD_ClientSubnet, 'OD_ClientSubnet', 3, ())  #225 (line in Coconut source)
            if _coconut_match_check_3:  #225 (line in Coconut source)
                src = _coconut_match_set_name_src  #225 (line in Coconut source)
                scp = _coconut_match_set_name_scp  #225 (line in Coconut source)
                ip = _coconut_match_set_name_ip  #225 (line in Coconut source)

                _coconut_where_subnet_0: T.Any = makeAddrRange(ip, src).addr  #230 (line in Coconut source)
                return (_word(1 if (isinstance)(ip, IPv4) else 2)  #226 (line in Coconut source)
                    + bytes([src, scp])  #227 (line in Coconut source)
                    + _coconut_where_subnet_0.word.to_bytes(addrBits(ip) // 8, "big")[:(src + 7) // 8])  #228 (line in Coconut source)


        if not _coconut_match_check_3:  #231 (line in Coconut source)
            if _coconut_match_args_len == 1:  #231 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0]  #231 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, OD_ECSgeneric if TYPE_CHECKING or _coconut_type(OD_ECSgeneric) is _coconut_type else _coconut_checkable(OD_ECSgeneric)):  #231 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_79, OD_ECSgeneric, 'OD_ECSgeneric', 4)  # type: _coconut_matched_fields  #231 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #231 (line in Coconut source)
                        _coconut_match_set_name_family = _coconut_match_temp_80[0]  #231 (line in Coconut source)
                        _coconut_match_set_name_src = _coconut_match_temp_80[1]  #231 (line in Coconut source)
                        _coconut_match_set_name_scp = _coconut_match_temp_80[2]  #231 (line in Coconut source)
                        _coconut_match_set_name_address = _coconut_match_temp_80[3]  #231 (line in Coconut source)
                        if not _coconut_match_kwargs:  #231 (line in Coconut source)
                            _coconut_match_check_3 = True  #231 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_80 is None:  #231 (line in Coconut source)
                        _coconut_match_check_3 = None  #231 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_79, OD_ECSgeneric, 'OD_ECSgeneric', 4, ())  #231 (line in Coconut source)
            if _coconut_match_check_3:  #231 (line in Coconut source)
                family = _coconut_match_set_name_family  #231 (line in Coconut source)
                src = _coconut_match_set_name_src  #231 (line in Coconut source)
                scp = _coconut_match_set_name_scp  #231 (line in Coconut source)
                address = _coconut_match_set_name_address  #231 (line in Coconut source)

                return (_word(family) + bytes([src, scp]) + address)  #232 (line in Coconut source)



        if not _coconut_match_check_3:  #221 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _option_value', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #221 (line in Coconut source)




@_coconut_tco  #236 (line in Coconut source)
def encode(msg: DNSMessage) -> bytes:  #236 (line in Coconut source)
    """
    encode :: DNSMessage -> ByteString
    -- raises a DNSError if a domain in it can't be one
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(_assembled)(_message(msg))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #236 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def encodeDNSHeader(hd: DNSHeader) -> bytes:  #244 (line in Coconut source)
    """encodeDNSHeader :: DNSHeader -> ByteString"""  #245 (line in Coconut source)
    return _coconut_tail_call_of(_assembled)(_header(hd))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDNSHeader)  #244 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def encodeDNSFlags(flags: DNSFlags) -> bytes:  #249 (line in Coconut source)
    """encodeDNSFlags :: DNSFlags -> ByteString"""  #250 (line in Coconut source)
    return _coconut_tail_call_of(_flags)(flags)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDNSFlags)  #249 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def encodeDomain(dom: Domain) -> bytes:  #254 (line in Coconut source)
    """encodeDomain :: Domain -> ByteString"""  #255 (line in Coconut source)
    return _coconut_tail_call_of(_assembled)([_Name(dom),])  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDomain)  #254 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def encodeMailbox(mailbox: Mailbox) -> bytes:  #259 (line in Coconut source)
    """encodeMailbox :: Mailbox -> ByteString"""  #260 (line in Coconut source)
    return _coconut_tail_call_of(_assembled)([_Name(mailbox, "@"),])  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeMailbox)  #259 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def encodeResourceRecord(rr: ResourceRecord) -> bytes:  #264 (line in Coconut source)
    """encodeResourceRecord :: ResourceRecord -> ByteString"""  #265 (line in Coconut source)
    return _coconut_tail_call_of(_assembled)(_record(rr))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeResourceRecord)  #264 (line in Coconut source)


__all__ = [  #269 (line in Coconut source)
    "encode",  #270 (line in Coconut source)
    "encodeDNSHeader",  #271 (line in Coconut source)
    "encodeDNSFlags",  #272 (line in Coconut source)
    "encodeDomain",  #273 (line in Coconut source)
    "encodeMailbox",  #274 (line in Coconut source)
    "encodeResourceRecord"]  #275 (line in Coconut source)
