#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x83110ca7

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Formatting/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Formatting.Internal: what a Format is, putting them together, and running
them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.io import stdout as _stdout  #9 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.System.IO import hPutStr  #11 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #11 (line in Coconut source)


#: int, for the modules that have a format of that name
if TYPE_CHECKING:  #15 (line in Coconut source)
    _Int = _coconut.TypeAliasType("_Int", 'int')  # type: _coconut.typing.TypeAlias  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _Int = _coconut_type_alias('_Int', 'int', _coconut.globals())  #15 (line in Coconut source)



if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_data_fields_Format(_coconut.data_ops, _coconut.NamedTuple("Format", [("arity", 'int'), ("runFormat", '_coconut.typing.Callable[..., str]')])):  #18 (line in Coconut source)
        pass  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _coconut_data_fields_Format = _coconut.NamedTuple("Format", [("arity", 'int'), ("runFormat", '_coconut.typing.Callable[..., str]')])  #18 (line in Coconut source)
class Format(_coconut_data_fields_Format):  #18 (line in Coconut source)
    """
    newtype Format r a = Format {runFormat :: (Builder -> r) -> a}
    -- how to write arity arguments, which runFormat takes all at once.
    --  Formats are put together with %, or with +, which can also have a str
    --  at its left (since "..." % x already means something in Python).
    --  (<>) is of formats that are all given the same arguments
    """  #25 (line in Coconut source)

    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('arity', 'runFormat')  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        arity: int  #18 (line in Coconut source)
        runFormat: _coconut.typing.Callable[..., str]  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arity, runFormat,) = _coconut.data_field_getters(2)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

    @_coconut_tco  #27 (line in Coconut source)
    def __mod__(self, other: _coconut.typing.Union[Format, str]) -> Format:  #27 (line in Coconut source)
        return _coconut_tail_call_of(_along)("", self, _format(other))  #27 (line in Coconut source)


    def __add__(self, other: _coconut.typing.Union[Format, str]) -> Format:  # type: ignore[override]  #29 (line in Coconut source)
        return self % other  # type: ignore[override]  #29 (line in Coconut source)


    def __radd__(self, other: _coconut.typing.Union[Format, str]) -> Format:  #31 (line in Coconut source)
        return _format(other) % self  #31 (line in Coconut source)


    def __mappend__(self, other: Format) -> Format:  #33 (line in Coconut source)
        return Format(  #34 (line in Coconut source)
            max(self.arity, other.arity),  #35 (line in Coconut source)
            lambda *xs: self.runFormat(*xs) + other.runFormat(*xs))  #36 (line in Coconut source)


    @staticmethod  #39 (line in Coconut source)
    def __mempty__() -> Format:  #40 (line in Coconut source)
        return Format(0, lambda *xs: "")  #40 (line in Coconut source)


    def __repr__(self) -> str:  #42 (line in Coconut source)
        return (f"<Format of {self.arity} argument{('' if self.arity == 1 else 's')}>")  #43 (line in Coconut source)


    #: a format, or text that's always the same

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arity', 'runFormat'))  #42 (line in Coconut source)

if TYPE_CHECKING:  #48 (line in Coconut source)
    AsFormat = _coconut.TypeAliasType("AsFormat", '_coconut.typing.Union[Format, str]')  # type: _coconut.typing.TypeAlias  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    AsFormat = _coconut_type_alias('AsFormat', '_coconut.typing.Union[Format, str]', _coconut.globals())  #48 (line in Coconut source)



if TYPE_CHECKING:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def _format(fmt: AsFormat) -> Format:  #51 (line in Coconut source)
        """The format that a value is."""  #51 (line in Coconut source)

        if _coconut.isinstance(fmt, Format):  #54 (line in Coconut source)
            _coconut_case_fmt_0 = fmt  #54 (line in Coconut source)
            return _coconut_case_fmt_0  #54 (line in Coconut source)
        return now(fmt)  #55 (line in Coconut source)


else:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    @_coconut_match_params('0 fmt', {"fmt": 'AsFormat', "return": 'Format'})  #51 (line in Coconut source)
    def _format(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
        """The format that a value is."""  #51 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
        if not _coconut_match_check_0:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #54 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Format):  #54 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_temp_0  #54 (line in Coconut source)
                    if not _coconut_match_kwargs:  #54 (line in Coconut source)
                        _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #54 (line in Coconut source)

                return fmt  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #55 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_1  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #55 (line in Coconut source)

                return _coconut_tail_call_of(now)(fmt)  #55 (line in Coconut source)



        if _coconut_match_check_0 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _format', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




def _along(between: str, first: Format, second: Format) -> Format:  #58 (line in Coconut source)
    return Format(first.arity + second.arity, lambda *xs: (  #59 (line in Coconut source)
        first.runFormat(*xs[:first.arity])  #60 (line in Coconut source)
        + between  #61 (line in Coconut source)
        + second.runFormat(*xs[first.arity:])))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #58 (line in Coconut source)


def now(text: str) -> Format:  #66 (line in Coconut source)
    """
    now :: Builder -> Format r r
    -- text that's always the same
    """  #70 (line in Coconut source)
    return Format(0, lambda: text)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(now)  #66 (line in Coconut source)


def later(func: _coconut.typing.Callable[[T.Any], str]) -> Format:  #74 (line in Coconut source)
    """
    later :: (a -> Builder) -> Format r (a -> r)
    -- a format for one argument
    """  #78 (line in Coconut source)
    return Format(1, func)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(later)  #74 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def mapf(func: _coconut.typing.Callable[[T.Any], T.Any], fmt: Format) -> Format:  #82 (line in Coconut source)
    """
    mapf :: (a -> b) -> Format r (b -> t) -> Format r (a -> t)
    -- what's done to the first argument before it's written
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(fmt._replace)(runFormat=lambda x, *rest: fmt.runFormat(func(x), *rest))  #87 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapf)  #82 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def _coconut_op_U25_U2b(first: AsFormat, second: AsFormat) -> Format:  #95 (line in Coconut source)
    """
    (%+) :: Format r a -> Format r' r -> Format r' a
    -- with a space between them
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(_along)(" ", _format(first), _format(second))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U2b)  #95 (line in Coconut source)


def _coconut_op_U3c_U25_U2b_U3e(first: Format, second: Format) -> Format:  #103 (line in Coconut source)
    """
    (<%+>) :: Format r (a -> r) -> Format r (a -> r) -> Format r (a -> r)
    -- the same argument twice, with a space between them
    """  #107 (line in Coconut source)
    return Format(  #108 (line in Coconut source)
        max(first.arity, second.arity),  #109 (line in Coconut source)
        lambda *xs: first.runFormat(*xs) + " " + second.runFormat(*xs))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U25_U2b_U3e)  #103 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def _coconut_op_U25_U2e(outer: Format, inner: Format) -> Format:  #114 (line in Coconut source)
    """
    (%.) :: Format r (Builder -> r') -> Format r' a -> Format r a
    -- writes with the first what the second wrote
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(inner._replace)(runFormat=lambda *xs: outer.runFormat(inner.runFormat(*xs)))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U2e)  #114 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def format(fmt: AsFormat, *args: T.Any) -> str:  #122 (line in Coconut source)
    """
    format :: Format Text a -> a
    -- the text of a format and all of its arguments (to give only some of
    --  them, or none, use Coconut's format$(fmt, ...))
    """  #127 (line in Coconut source)
    made = _format(fmt)  #128 (line in Coconut source)
    if len(args) != made.arity:  #129 (line in Coconut source)
        error(f"format: given {len(args)} of the format's {made.arity} arguments")  #130 (line in Coconut source)
    return _coconut_tail_call_of(made.runFormat)(*args)  #131 (line in Coconut source)


#: sformat :: Format Strict.Text a -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(format)  #122 (line in Coconut source)


sformat = format  #135 (line in Coconut source)

#: bprint :: Format Builder a -> a
bprint = format  #138 (line in Coconut source)

#: bformat :: Format Builder a -> a
bformat = format  #141 (line in Coconut source)

#: formatToString :: Format String a -> a
formatToString = format  #144 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def formatted(func: _coconut.typing.Callable[[str], T.Any], fmt: AsFormat, *args: T.Any) -> T.Any:  #147 (line in Coconut source)
    """
    formatted :: FromBuilder t => (t -> o) -> Format o a -> a
    -- gives the text to a function
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(func)(format(fmt, *args))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatted)  #147 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def fprint(fmt: AsFormat, *args: T.Any) -> T.Any:  #155 (line in Coconut source)
    """fprint :: MonadIO m => Format (m ()) a -> a"""  #156 (line in Coconut source)
    return _coconut_tail_call_of(hprint)(_stdout, fmt, *args)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fprint)  #155 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def fprintLn(fmt: AsFormat, *args: T.Any) -> T.Any:  #160 (line in Coconut source)
    """fprintLn :: MonadIO m => Format (m ()) a -> a"""  #161 (line in Coconut source)
    return _coconut_tail_call_of(hprintLn)(_stdout, fmt, *args)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fprintLn)  #160 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def hprint(handle: T.Any, fmt: AsFormat, *args: T.Any) -> T.Any:  #165 (line in Coconut source)
    """hprint :: MonadIO m => Handle -> Format (m ()) a -> a"""  #166 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(hPutStr(handle, format(fmt, *args)))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hprint)  #165 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def hprintLn(handle: T.Any, fmt: AsFormat, *args: T.Any) -> T.Any:  #170 (line in Coconut source)
    """hprintLn :: MonadIO m => Handle -> Format (m ()) a -> a"""  #171 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(hPutStrLn(handle, format(fmt, *args)))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hprintLn)  #170 (line in Coconut source)


__all__ = [  #175 (line in Coconut source)
    "Format",  #176 (line in Coconut source)
    "now",  #177 (line in Coconut source)
    "later",  #178 (line in Coconut source)
    "mapf",  #179 (line in Coconut source)
    "format",  #180 (line in Coconut source)
    "sformat",  #181 (line in Coconut source)
    "bprint",  #182 (line in Coconut source)
    "bformat",  #183 (line in Coconut source)
    "formatToString",  #184 (line in Coconut source)
    "formatted",  #185 (line in Coconut source)
    "fprint",  #186 (line in Coconut source)
    "fprintLn",  #187 (line in Coconut source)
    "hprint",  #188 (line in Coconut source)
    "hprintLn",  #189 (line in Coconut source)
    "AsFormat", "_coconut_op_U25_U2b", "_coconut_op_U3c_U25_U2b_U3e", "_coconut_op_U25_U2e"]  #190 (line in Coconut source)
