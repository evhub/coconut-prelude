#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xca7803fe

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Data/Attoparsec/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Attoparsec.Internal: the parsers that Data.Attoparsec.Text and
Data.Attoparsec.ByteString share, and what runs them.

A parser is a tree of actions, which _run interprets with an explicit stack of
what's left to do, so long chains of binds don't overflow Python's stack. When
it runs out of input, it returns a Partial that holds that stack.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import re as _re  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.base.classes import Monadic  #13 (line in Coconut source)
from prelude.base.classes import asTypeOf  #13 (line in Coconut source)
from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import print  #14 (line in Coconut source)
from prelude.base.show import showParen  #15 (line in Coconut source)
from prelude.base.show import showString  #15 (line in Coconut source)
from prelude.base.show import showsPrec  #15 (line in Coconut source)
from prelude.base.show import ShowS  #15 (line in Coconut source)
from prelude.base.trampoline import Bind  #16 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.base.types import Either  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #18 (line in Coconut source)
from prelude.Data.Scientific import _number  #18 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #43 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_fields_Parser(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __match_args__ = ('action',)  #21 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'Parser[_coconut.typing.Any]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def action(self) -> 'T.Any':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_Parser(_coconut.typing.NamedTuple("Parser", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class Parser(_coconut_data_fields_Parser[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
    """
    data Parser i a
    -- a parser of strs or of bytes. As an Alternative (or a Monoid),
    --  x `alt` y runs y from where x started if x fails, no matter how much
    --  x had read.
    """  #27 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('action',)  #21 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        action: T.Any  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

    @staticmethod  #28 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Parser[_coconut_typevar_B_0]:  #29 (line in Coconut source)
        return Parser(_Return(x))  #29 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Parser[_coconut_typevar_B_1]:  #31 (line in Coconut source)
        return Parser(Bind(self, lambda x: Parser(_Return(func(x)))))  #31 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Parser[_coconut_typevar_B_2]]) -> Parser[_coconut_typevar_B_2]:  #33 (line in Coconut source)
        return Parser(Bind(self, func))  #33 (line in Coconut source)


    @staticmethod  #35 (line in Coconut source)
    def __fail__(msg: str) -> Parser[T.Any]:  #36 (line in Coconut source)
        return Parser(_Fail("Failed reading: " + msg))  #36 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def __empty__() -> Parser[T.Any]:  #39 (line in Coconut source)
        return _coconut_tail_call_of(Parser.__fail__)("empty")  #39 (line in Coconut source)


    def __alt__(self, other: Parser[_coconut_typevar_B_3]) -> Parser[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #41 (line in Coconut source)
        return Parser(_Alt(self, other))  #41 (line in Coconut source)


    def __mappend__(self, other: Parser[_coconut_typevar_B_4]) -> Parser[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_4]]:  #43 (line in Coconut source)
        return Parser(_Alt(self, other))  #43 (line in Coconut source)


    @staticmethod  #45 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def __mempty__() -> Parser[T.Any]:  #46 (line in Coconut source)
        return _coconut_tail_call_of(Parser.__fail__)("mempty")  #46 (line in Coconut source)


    def __repr__(self) -> str:  #48 (line in Coconut source)
        return "<Parser>"  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #48 (line in Coconut source)

@_coconut_tco  #51 (line in Coconut source)
def asParser(p: T.Any) -> Parser[T.Any]:  #51 (line in Coconut source)
    """
    asParser :: Parser i a -> Parser i a
    -- resolves placeholders like pure(x) to Parser
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, _nullParser)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParser)  #51 (line in Coconut source)


class _coconut_union_IResult(_coconut.union_base):  #59 (line in Coconut source)
    """
    data IResult i r = Fail i [String] String | Partial (i -> IResult i r) | Done i r
    -- the result of a parser: it failed (with the rest of the input, the
    --  names that <?> gave to what it was parsing, and a message), it needs
    --  more input (call resume with it, or with an empty str or bytes if
    --  there isn't any), or it's done (with the rest of the input)
    """  #66 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    if TYPE_CHECKING:  #59 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Fail], _coconut.typing.Type[Partial], _coconut.typing.Type[Done]], ...]]'  #59 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IResult]]'  #59 (line in Coconut source)
    else:  #59 (line in Coconut source)
        _coconut_union_variants = ('Fail', 'Partial', 'Done')  #59 (line in Coconut source)

    if TYPE_CHECKING:  #72 (line in Coconut source)
        def __fmap__(self: IResult, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IResult:  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #72 (line in Coconut source)
    else:  #72 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'IResult'}, classdict=_coconut.locals())  #72 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #72 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #72 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #72 (line in Coconut source)
            if not _coconut_match_check_0:  #74 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
                if TYPE_CHECKING:  #74 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #74 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #74 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #74 (line in Coconut source)
                    rest = _coconut_sentinel  #74 (line in Coconut source)
                    x = _coconut_sentinel  #74 (line in Coconut source)
                    func = _coconut_sentinel  #74 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #74 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #74 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Done):  #74 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Done and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, Done, 'Done', 2)  #74 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #74 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #74 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_2[0]  #74 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[1]  #74 (line in Coconut source)
                            if not _coconut_match_kwargs:  #74 (line in Coconut source)
                                _coconut_match_check_0 = True  #74 (line in Coconut source)
                if _coconut_match_check_0:  #74 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #74 (line in Coconut source)
                    x = _coconut_match_set_name_x  #74 (line in Coconut source)
                    func = _coconut_match_set_name_func  #74 (line in Coconut source)

                    return Done(rest, func(x))  #74 (line in Coconut source)

            if not _coconut_match_check_0:  #75 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
                if TYPE_CHECKING:  #75 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #75 (line in Coconut source)
                    _coconut_match_set_name_resume = _coconut_sentinel  #75 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #75 (line in Coconut source)
                    resume = _coconut_sentinel  #75 (line in Coconut source)
                    func = _coconut_sentinel  #75 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #75 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #75 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Partial):  #75 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Partial and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Partial, 'Partial', 1)  #75 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #75 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #75 (line in Coconut source)
                            _coconut_match_set_name_resume = _coconut_match_temp_5[0]  #75 (line in Coconut source)
                            if not _coconut_match_kwargs:  #75 (line in Coconut source)
                                _coconut_match_check_0 = True  #75 (line in Coconut source)
                if _coconut_match_check_0:  #75 (line in Coconut source)
                    resume = _coconut_match_set_name_resume  #75 (line in Coconut source)
                    func = _coconut_match_set_name_func  #75 (line in Coconut source)

                    return Partial(_coconut_base_compose(resume, (_coconut.operator.methodcaller("__fmap__", func), 0, False)))  #75 (line in Coconut source)

            if not _coconut_match_check_0:  #76 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #76 (line in Coconut source)
                if TYPE_CHECKING:  #76 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                    _coconut_match_set_name_failed = _coconut_sentinel  #76 (line in Coconut source)
                    failed = _coconut_sentinel  #76 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("failed" not in _coconut_match_kwargs):  #76 (line in Coconut source)
                    _coconut_match_set_name_failed = _coconut_match_args[0]  #76 (line in Coconut source)
                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                        _coconut_match_check_0 = True  #76 (line in Coconut source)
                if _coconut_match_check_0:  #76 (line in Coconut source)
                    failed = _coconut_match_set_name_failed  #76 (line in Coconut source)

                    return failed  #76 (line in Coconut source)


            if _coconut_match_check_0 is False:  #72 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__:', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




    if TYPE_CHECKING:  #78 (line in Coconut source)
        @_coconut_tco  #78 (line in Coconut source)
        def __showsPrec__(self: IResult, d: int) -> ShowS:  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #78 (line in Coconut source)
    else:  #78 (line in Coconut source)
        @_coconut_tco  #78 (line in Coconut source)
        @_coconut_match_params('1 self, d', {"d": 'int', "return": 'ShowS'}, classdict=_coconut.locals())  #79 (line in Coconut source)
        def __showsPrec__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #78 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #78 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #78 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #78 (line in Coconut source)
            if not _coconut_match_check_1:  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
                if TYPE_CHECKING:  #80 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_sentinel  #80 (line in Coconut source)
                    d = _coconut_sentinel  #80 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #80 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #80 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Partial):  #80 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Partial and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Partial, 'Partial', 1)  #80 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_7  #80 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #80 (line in Coconut source)
                            if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                _coconut_match_check_1 = True  #80 (line in Coconut source)
                if _coconut_match_check_1:  #80 (line in Coconut source)
                    d = _coconut_match_set_name_d  #80 (line in Coconut source)

                    return _coconut_tail_call_of(showParen)(d > 10, showString("Partial _"))  #80 (line in Coconut source)

            if not _coconut_match_check_1:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
                if TYPE_CHECKING:  #81 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #81 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_sentinel  #81 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_sentinel  #81 (line in Coconut source)
                    result = _coconut_sentinel  #81 (line in Coconut source)
                    d = _coconut_sentinel  #81 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #81 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #81 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_9  #81 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_10  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_1 = True  #81 (line in Coconut source)
                if _coconut_match_check_1:  #81 (line in Coconut source)
                    result = _coconut_match_set_name_result  #81 (line in Coconut source)
                    d = _coconut_match_set_name_d  #81 (line in Coconut source)

                    _coconut_where_shown_0 = " ".join([type(result).__name__, *(showsPrec(11, x)("") for x in result)])  #82 (line in Coconut source)


# What a Parser can hold (besides a Bind), for _run to interpret:


                    return _coconut_tail_call_of(showParen)(d > 10, showString(_coconut_where_shown_0))  #81 (line in Coconut source)


            if _coconut_match_check_1 is False:  #78 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __showsPrec__:', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #59 (line in Coconut source)
_coconut.class_named(_coconut_py_str('IResult'))(_coconut_union_IResult)  #59 (line in Coconut source)
class Fail(_coconut_union_IResult, _coconut.typing.NamedTuple("Fail", [("rest", 'T.Any'), ("contexts", 'T.List[str]'), ("msg", 'str')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('rest', 'contexts', 'msg')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        rest: T.Any  #67 (line in Coconut source)
        contexts: T.List[str]  #67 (line in Coconut source)
        msg: str  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rest, contexts, msg,) = _coconut.data_field_getters(3)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rest', 'contexts', 'msg'))  #67 (line in Coconut source)
class Partial(_coconut_union_IResult, _coconut.typing.NamedTuple("Partial", [("resume", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('resume',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        resume: _coconut.typing.Callable[[T.Any], T.Any]  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resume,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resume',))  #68 (line in Coconut source)
class Done(_coconut_union_IResult, _coconut.typing.NamedTuple("Done", [("rest", 'T.Any'), ("x", 'T.Any')]), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('rest', 'x')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        rest: T.Any  #69 (line in Coconut source)
        x: T.Any  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rest, x,) = _coconut.data_field_getters(2)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rest', 'x'))  #69 (line in Coconut source)

if TYPE_CHECKING:  #59 (line in Coconut source)
    IResult = Fail | Partial | Done  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    _coconut_union_IResult.__union_variants__ = (Fail, Partial, Done)  #59 (line in Coconut source)
    _coconut_union_IResult.__union__ = _coconut_union_IResult  #59 (line in Coconut source)
    IResult = _coconut_union_IResult  #59 (line in Coconut source)

class _Return(_coconut.collections.namedtuple("_Return", ('x',))):  #88 (line in Coconut source)
    """pure(x)."""  #89 (line in Coconut source)


    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('x',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)

class _Fail(_coconut.collections.namedtuple("_Fail", ('msg',))):  #92 (line in Coconut source)
    """Fails with msg."""  #93 (line in Coconut source)


    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('msg',)  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)

class _Read(_coconut.collections.namedtuple("_Read", ('step',))):  #96 (line in Coconut source)
    """
    Reads some input: step(buf, start, done) returns Right((result, new
    start)), Left(an error message), or, if it needs more than what's in
    buf[start:], a step to go on with (which it shouldn't do if done), or a
    _Wait with one.
    """  #102 (line in Coconut source)


    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('step',)  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step,) = _coconut.data_field_getters(1)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)

class _Wait(_coconut.collections.namedtuple("_Wait", ('size', 'step'))):  #105 (line in Coconut source)
    """A step that can't go on until there are size elements to read, so that the pieces until then can be joined at once."""  #106 (line in Coconut source)


    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('size', 'step')  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, step,) = _coconut.data_field_getters(2)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)

class _Alt(_coconut.collections.namedtuple("_Alt", ('first', 'second'))):  #109 (line in Coconut source)
    """first `alt` second."""  #110 (line in Coconut source)


    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('first', 'second')  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)

class _Named(_coconut.collections.namedtuple("_Named", ('name', 'p'))):  #113 (line in Coconut source)
    """p <?> name."""  #114 (line in Coconut source)


    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('name', 'p')  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, p,) = _coconut.data_field_getters(2)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)

class _LookAhead(_coconut.collections.namedtuple("_LookAhead", ('p',))):  #117 (line in Coconut source)
    """Runs p, and goes back to where it started."""  #118 (line in Coconut source)


    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('p',)  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p,) = _coconut.data_field_getters(1)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)

class _Match(_coconut.collections.namedtuple("_Match", ('p',))):  #121 (line in Coconut source)
    """Runs p, and gives the input that it read as well."""  #122 (line in Coconut source)


# The interpreter. The input is a buffer, which starts at position base of the
#  whole input; pos counts from there too. The frames are what's left to do, as
#  a linked list, (frame, rest) or (): a function from a Bind, or one of the
#  data types below.


    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('p',)  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p,) = _coconut.data_field_getters(1)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)

class _Input(_coconut.collections.namedtuple("_Input", ('buf', 'base', 'done'))):  #131 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('buf', 'base', 'done')  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (buf, base, done,) = _coconut.data_field_getters(3)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)



class _Or(_coconut.collections.namedtuple("_Or", ('second', 'pos'))):  #134 (line in Coconut source)
    """If this fails, runs second from pos."""  #135 (line in Coconut source)


    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('second', 'pos')  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (second, pos,) = _coconut.data_field_getters(2)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)

class _Back(_coconut.collections.namedtuple("_Back", ('pos',))):  #138 (line in Coconut source)
    """Goes back to pos."""  #139 (line in Coconut source)


    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('pos',)  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pos,) = _coconut.data_field_getters(1)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)

class _Matched(_coconut.collections.namedtuple("_Matched", ('pos',))):  #142 (line in Coconut source)
    """Adds the input since pos to the result."""  #143 (line in Coconut source)


    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('pos',)  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pos,) = _coconut.data_field_getters(1)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)

class _Name(_coconut.collections.namedtuple("_Name", ('name',))):  #146 (line in Coconut source)
    """Adds name to an error's contexts."""  #147 (line in Coconut source)


    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('name',)  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def _run(p: Parser[T.Any], inp: _Input, pos: int, frames: T.Any) -> IResult:  #150 (line in Coconut source)
    while True:  #150 (line in Coconut source)
        _coconut_case_match_to_0 = p.action  #151 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #152 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #152 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #152 (line in Coconut source)
            inner = _coconut_sentinel  #152 (line in Coconut source)
            func = _coconut_sentinel  #152 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Bind):  #152 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #152 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #152 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_11[0]  #152 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11[1]  #152 (line in Coconut source)
                _coconut_case_match_check_0 = True  #152 (line in Coconut source)
        if _coconut_case_match_check_0:  #152 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #152 (line in Coconut source)
            func = _coconut_match_set_name_func  #152 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #152 (line in Coconut source)
            try:  #153 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #153 (line in Coconut source)
            except _coconut.NameError:  #153 (line in Coconut source)
                _coconut_tre_check_0 = False  #153 (line in Coconut source)
            if _coconut_tre_check_0:  #153 (line in Coconut source)
                (p, inp, pos, frames,) = (asParser(inner), inp, pos, (func, frames),)  #153 (line in Coconut source)
                continue  #153 (line in Coconut source)
            else:  #153 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asParser(inner), inp, pos, (func, frames))  #153 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #154 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #154 (line in Coconut source)
                step = _coconut_sentinel  #154 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Read):  #154 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Read and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Read, '_Read', 1)  #154 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #154 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_12[0]  #154 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_case_match_check_0:  #154 (line in Coconut source)
                step = _coconut_match_set_name_step  #154 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #154 (line in Coconut source)
                return _coconut_tail_call_of(_step)(step, inp, pos, frames)  #155 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #156 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #156 (line in Coconut source)
                x = _coconut_sentinel  #156 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Return):  #156 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Return and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Return, '_Return', 1)  #156 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #156 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13[0]  #156 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #156 (line in Coconut source)
            if _coconut_case_match_check_0:  #156 (line in Coconut source)
                x = _coconut_match_set_name_x  #156 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #156 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(x, inp, pos, frames)  #157 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #158 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_second = _coconut_sentinel  #158 (line in Coconut source)
                first = _coconut_sentinel  #158 (line in Coconut source)
                second = _coconut_sentinel  #158 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #158 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Alt and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Alt, '_Alt', 2)  #158 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #158 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_14[0]  #158 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_14[1]  #158 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #158 (line in Coconut source)
            if _coconut_case_match_check_0:  #158 (line in Coconut source)
                first = _coconut_match_set_name_first  #158 (line in Coconut source)
                second = _coconut_match_set_name_second  #158 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #158 (line in Coconut source)
                try:  #159 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #159 (line in Coconut source)
                except _coconut.NameError:  #159 (line in Coconut source)
                    _coconut_tre_check_0 = False  #159 (line in Coconut source)
                if _coconut_tre_check_0:  #159 (line in Coconut source)
                    (p, inp, pos, frames,) = (asParser(first), inp, pos, (_Or(second, pos), frames),)  #159 (line in Coconut source)
                    continue  #159 (line in Coconut source)
                else:  #159 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asParser(first), inp, pos, (_Or(second, pos), frames))  #159 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_named = _coconut_sentinel  #160 (line in Coconut source)
                name = _coconut_sentinel  #160 (line in Coconut source)
                named = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Named):  #160 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Named and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Named, '_Named', 2)  #160 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #160 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_15[0]  #160 (line in Coconut source)
                    _coconut_match_set_name_named = _coconut_match_temp_15[1]  #160 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_case_match_check_0:  #160 (line in Coconut source)
                name = _coconut_match_set_name_name  #160 (line in Coconut source)
                named = _coconut_match_set_name_named  #160 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
                try:  #161 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #161 (line in Coconut source)
                except _coconut.NameError:  #161 (line in Coconut source)
                    _coconut_tre_check_0 = False  #161 (line in Coconut source)
                if _coconut_tre_check_0:  #161 (line in Coconut source)
                    (p, inp, pos, frames,) = (asParser(named), inp, pos, (_Name(name), frames),)  #161 (line in Coconut source)
                    continue  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asParser(named), inp, pos, (_Name(name), frames))  #161 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #162 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #162 (line in Coconut source)
                msg = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Fail):  #162 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Fail and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Fail, '_Fail', 1)  #162 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #162 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_16[0]  #162 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #162 (line in Coconut source)
            if _coconut_case_match_check_0:  #162 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #162 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #162 (line in Coconut source)
                return _coconut_tail_call_of(_give_up)([], msg, inp, pos, frames)  #163 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #164 (line in Coconut source)
                _coconut_match_set_name_ahead = _coconut_sentinel  #164 (line in Coconut source)
                ahead = _coconut_sentinel  #164 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #164 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _LookAhead and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _LookAhead, '_LookAhead', 1)  #164 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #164 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_match_temp_17[0]  #164 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #164 (line in Coconut source)
            if _coconut_case_match_check_0:  #164 (line in Coconut source)
                ahead = _coconut_match_set_name_ahead  #164 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #164 (line in Coconut source)
                try:  #165 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #165 (line in Coconut source)
                except _coconut.NameError:  #165 (line in Coconut source)
                    _coconut_tre_check_0 = False  #165 (line in Coconut source)
                if _coconut_tre_check_0:  #165 (line in Coconut source)
                    (p, inp, pos, frames,) = (asParser(ahead), inp, pos, (_Back(pos), frames),)  #165 (line in Coconut source)
                    continue  #165 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asParser(ahead), inp, pos, (_Back(pos), frames))  #165 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #166 (line in Coconut source)
                _coconut_match_set_name_matched = _coconut_sentinel  #166 (line in Coconut source)
                matched = _coconut_sentinel  #166 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Match):  #166 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Match and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Match, '_Match', 1)  #166 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #166 (line in Coconut source)
                    _coconut_match_set_name_matched = _coconut_match_temp_18[0]  #166 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #166 (line in Coconut source)
            if _coconut_case_match_check_0:  #166 (line in Coconut source)
                matched = _coconut_match_set_name_matched  #166 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #166 (line in Coconut source)
                try:  #167 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #167 (line in Coconut source)
                except _coconut.NameError:  #167 (line in Coconut source)
                    _coconut_tre_check_0 = False  #167 (line in Coconut source)
                if _coconut_tre_check_0:  #167 (line in Coconut source)
                    (p, inp, pos, frames,) = (asParser(matched), inp, pos, (_Matched(pos), frames),)  #167 (line in Coconut source)
                    continue  #167 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asParser(matched), inp, pos, (_Matched(pos), frames))  #167 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #168 (line in Coconut source)
            raise TypeError(f"not a Parser: {p!r}")  #169 (line in Coconut source)
        return None  #150 (line in Coconut source)

_coconut_recursive_func_0 = _run  #150 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #150 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _step(step: T.Any, inp: _Input, pos: int, frames: T.Any) -> IResult:  #172 (line in Coconut source)
    _coconut_case_match_to_1 = step(inp.buf, pos - inp.base, inp.done)  #173 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #174 (line in Coconut source)
    if TYPE_CHECKING:  #174 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #174 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #174 (line in Coconut source)
        _coconut_match_set_name_new_start = _coconut_sentinel  #174 (line in Coconut source)
        x = _coconut_sentinel  #174 (line in Coconut source)
        new_start = _coconut_sentinel  #174 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right):  #174 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #174 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_temp_19[0]  #174 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #174 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20[0]  #174 (line in Coconut source)
                _coconut_match_set_name_new_start = _coconut_match_temp_20[1]  #174 (line in Coconut source)
                _coconut_case_match_check_1 = True  #174 (line in Coconut source)
    if _coconut_case_match_check_1:  #174 (line in Coconut source)
        x = _coconut_match_set_name_x  #174 (line in Coconut source)
        new_start = _coconut_match_set_name_new_start  #174 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #174 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((x, new_start)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #174 (line in Coconut source)
        return _coconut_tail_call_of(_succeed)(x, inp, inp.base + new_start, frames)  #175 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #176 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #176 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #176 (line in Coconut source)
            msg = _coconut_sentinel  #176 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left):  #176 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #176 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_21[0]  #176 (line in Coconut source)
                _coconut_case_match_check_1 = True  #176 (line in Coconut source)
        if _coconut_case_match_check_1:  #176 (line in Coconut source)
            msg = _coconut_match_set_name_msg  #176 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #176 (line in Coconut source)
            return _coconut_tail_call_of(_give_up)([], msg, inp, pos, frames)  #177 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #178 (line in Coconut source)
        if TYPE_CHECKING:  #178 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #178 (line in Coconut source)
        _coconut_case_match_check_1 = True  #178 (line in Coconut source)
        if _coconut_case_match_check_1 and not (inp.done):  #178 (line in Coconut source)
            _coconut_case_match_check_1 = False  #178 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                assert inp.done  #178 (line in Coconut source)
            return _coconut_tail_call_of(_give_up)([], "not enough input", inp, pos, frames)  #179 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #180 (line in Coconut source)
        if TYPE_CHECKING:  #180 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #180 (line in Coconut source)
            _coconut_match_set_name_size = _coconut_sentinel  #180 (line in Coconut source)
            _coconut_match_set_name_later = _coconut_sentinel  #180 (line in Coconut source)
            size = _coconut_sentinel  #180 (line in Coconut source)
            later = _coconut_sentinel  #180 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Wait):  #180 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Wait and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _Wait, '_Wait', 2)  #180 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #180 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_22[0]  #180 (line in Coconut source)
                _coconut_match_set_name_later = _coconut_match_temp_22[1]  #180 (line in Coconut source)
                _coconut_case_match_check_1 = True  #180 (line in Coconut source)
        if _coconut_case_match_check_1:  #180 (line in Coconut source)
            size = _coconut_match_set_name_size  #180 (line in Coconut source)
            later = _coconut_match_set_name_later  #180 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #180 (line in Coconut source)
            waiting = _trimmed(inp, pos, frames)  #181 (line in Coconut source)
            return Partial(_coconut_partial(_gather, later, waiting, pos, frames, size - len(waiting.buf) + pos - waiting.base, ()))  #182 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #183 (line in Coconut source)
        if TYPE_CHECKING:  #183 (line in Coconut source)
            more = _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #183 (line in Coconut source)
            try: assert not _coconut.isinstance(_coconut_case_match_to_1, (_coconut.unhandled_data_type(Left, 1)[0] or Left, _Wait))  #183 (line in Coconut source)
            finally: pass  #183 (line in Coconut source)
        more = _coconut_case_match_to_1  #183 (line in Coconut source)
        return Partial(_coconut_partial(_resume, more, _trimmed(inp, pos, frames), pos, frames))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #172 (line in Coconut source)


def _trimmed(inp: _Input, pos: int, frames: T.Any) -> _Input:  #187 (line in Coconut source)
    """Drops the input that's been read, unless something could go back to it."""  #188 (line in Coconut source)
    return inp if _goes_back(frames) else _Input(inp.buf[pos - inp.base:], pos, inp.done)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trimmed)  #187 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def _goes_back(frames: T.Any) -> bool:  #192 (line in Coconut source)
    while True:  #192 (line in Coconut source)
        _coconut_case_match_to_2 = frames  #193 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #194 (line in Coconut source)
        if TYPE_CHECKING:  #194 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #194 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_sentinel  #194 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #194 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_case_match_to_2[0]  #194 (line in Coconut source)
            _coconut_case_match_check_2 = True  #194 (line in Coconut source)
        if _coconut_case_match_check_2:  #194 (line in Coconut source)
            _coconut_case_match_check_2 = False  #194 (line in Coconut source)
            if not _coconut_case_match_check_2:  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, _Or):  #194 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Or and _coconut.len(_coconut_match_temp_23) == 2 else _coconut_match_data_fields(_coconut_match_temp_23, _Or, '_Or', 2)  #194 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #194 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #194 (line in Coconut source)

            if not _coconut_case_match_check_2:  #194 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_temp_23  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, _Back):  #194 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Back and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, _Back, '_Back', 1)  #194 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #194 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #194 (line in Coconut source)

            if not _coconut_case_match_check_2:  #194 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_temp_23  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, _Matched):  #194 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is _Matched and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, _Matched, '_Matched', 1)  #194 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #194 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #194 (line in Coconut source)


        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #194 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Or(_, _) | _Back(_) | _Matched(_), _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #194 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #194 (line in Coconut source)
            return True  #195 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #196 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #196 (line in Coconut source)
                rest = _coconut_sentinel  #196 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #196 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_2[1]  #196 (line in Coconut source)
                _coconut_case_match_check_2 = True  #196 (line in Coconut source)
            if _coconut_case_match_check_2:  #196 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #196 (line in Coconut source)
            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #196 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #196 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #196 (line in Coconut source)
                try:  #197 (line in Coconut source)
                    _coconut_tre_check_0 = _goes_back is _coconut_recursive_func_1  #197 (line in Coconut source)
                except _coconut.NameError:  #197 (line in Coconut source)
                    _coconut_tre_check_0 = False  #197 (line in Coconut source)
                if _coconut_tre_check_0:  #197 (line in Coconut source)
                    (frames,) = (rest,)  #197 (line in Coconut source)
                    continue  #197 (line in Coconut source)
                else:  #197 (line in Coconut source)
                    return _coconut_tail_call_of(_goes_back)(rest)  #197 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #198 (line in Coconut source)
            return False  #199 (line in Coconut source)
        return None  #192 (line in Coconut source)

_coconut_recursive_func_1 = _goes_back  #192 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_goes_back)  #192 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def _resume(step: T.Any, inp: _Input, pos: int, frames: T.Any, chunk: _coconut.typing.Union[str, bytes]) -> IResult:  #202 (line in Coconut source)
    return _coconut_tail_call_of(_step)(step, _Input(inp.buf + chunk, inp.base, not chunk), pos, frames)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resume)  #202 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def _gather(  #206 (line in Coconut source)
    step: T.Any, inp: _Input, pos: int, frames: T.Any, missing: float, pieces: T.Any, chunk: T.Any  #207 (line in Coconut source)
    ) -> IResult:  #208 (line in Coconut source)
    """Collects pieces (a linked list, last one first) until none are missing."""  #209 (line in Coconut source)
    if chunk and len(chunk) < missing:  #210 (line in Coconut source)
        return Partial(_coconut_partial(_gather, step, inp, pos, frames, missing - len(chunk), (chunk, pieces)))  #211 (line in Coconut source)
    arrived = [inp.buf, *reversed(list(unfold(lambda cell: cell or None, pieces))), chunk]  #212 (line in Coconut source)
    return _coconut_tail_call_of(_step)(step, _Input(chunk[:0].join(arrived), inp.base, not chunk), pos, frames)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gather)  #206 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def _succeed(x: T.Any, inp: _Input, pos: int, frames: T.Any) -> IResult:  #216 (line in Coconut source)
    while True:  #216 (line in Coconut source)
        _coconut_case_match_to_3 = frames  #217 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #218 (line in Coconut source)
        if TYPE_CHECKING:  #218 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #218 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #218 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_sentinel  #218 (line in Coconut source)
            rest = _coconut_sentinel  #218 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #218 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_3[0]  #218 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #218 (line in Coconut source)
            _coconut_case_match_check_3 = True  #218 (line in Coconut source)
        if _coconut_case_match_check_3:  #218 (line in Coconut source)
            _coconut_case_match_check_3 = False  #218 (line in Coconut source)
            if not _coconut_case_match_check_3:  #218 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, _Or):  #218 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is _Or and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, _Or, '_Or', 2)  #218 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #218 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #218 (line in Coconut source)

            if not _coconut_case_match_check_3:  #218 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_temp_29  #218 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, _Name):  #218 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is _Name and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, _Name, '_Name', 1)  #218 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #218 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #218 (line in Coconut source)


        if _coconut_case_match_check_3:  #218 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #218 (line in Coconut source)
        if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #218 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Or(_, _) | _Name(_), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #218 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #218 (line in Coconut source)
            try:  #219 (line in Coconut source)
                _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #219 (line in Coconut source)
            except _coconut.NameError:  #219 (line in Coconut source)
                _coconut_tre_check_0 = False  #219 (line in Coconut source)
            if _coconut_tre_check_0:  #219 (line in Coconut source)
                (x, inp, pos, frames,) = (x, inp, pos, rest,)  #219 (line in Coconut source)
                continue  #219 (line in Coconut source)
            else:  #219 (line in Coconut source)
                return _coconut_tail_call_of(_succeed)(x, inp, pos, rest)  #219 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #220 (line in Coconut source)
            if not TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_3) if (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence)) else -1  #220 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #220 (line in Coconut source)
                if TYPE_CHECKING:  #220 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #220 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_sentinel  #220 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #220 (line in Coconut source)
                    start = _coconut_sentinel  #220 (line in Coconut source)
                    rest = _coconut_sentinel  #220 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #220 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_case_match_to_3[0]  #220 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #220 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, _Back):  #220 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is _Back and _coconut.len(_coconut_match_temp_33) == 1 else _coconut_match_data_fields(_coconut_match_temp_33, _Back, '_Back', 1)  #220 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #220 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_34[0]  #220 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #220 (line in Coconut source)
                if _coconut_case_match_check_3:  #220 (line in Coconut source)
                    start = _coconut_match_set_name_start  #220 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #220 (line in Coconut source)
                if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #220 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Back(start), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #220 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #220 (line in Coconut source)
                try:  #221 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #221 (line in Coconut source)
                except _coconut.NameError:  #221 (line in Coconut source)
                    _coconut_tre_check_0 = False  #221 (line in Coconut source)
                if _coconut_tre_check_0:  #221 (line in Coconut source)
                    (x, inp, pos, frames,) = (x, inp, start, rest,)  #221 (line in Coconut source)
                    continue  #221 (line in Coconut source)
                else:  #221 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)(x, inp, start, rest)  #221 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #222 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #222 (line in Coconut source)
                if TYPE_CHECKING:  #222 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #222 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_sentinel  #222 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #222 (line in Coconut source)
                    start = _coconut_sentinel  #222 (line in Coconut source)
                    rest = _coconut_sentinel  #222 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #222 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_case_match_to_3[0]  #222 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #222 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, _Matched):  #222 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is _Matched and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, _Matched, '_Matched', 1)  #222 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #222 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_36[0]  #222 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #222 (line in Coconut source)
                if _coconut_case_match_check_3:  #222 (line in Coconut source)
                    start = _coconut_match_set_name_start  #222 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #222 (line in Coconut source)
                if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #222 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Matched(start), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #222 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #222 (line in Coconut source)
                try:  #223 (line in Coconut source)
                    _coconut_tre_check_0 = _succeed is _coconut_recursive_func_2  #223 (line in Coconut source)
                except _coconut.NameError:  #223 (line in Coconut source)
                    _coconut_tre_check_0 = False  #223 (line in Coconut source)
                if _coconut_tre_check_0:  #223 (line in Coconut source)
                    (x, inp, pos, frames,) = ((inp.buf[start - inp.base:pos - inp.base], x), inp, pos, rest,)  #223 (line in Coconut source)
                    continue  #223 (line in Coconut source)
                else:  #223 (line in Coconut source)
                    return _coconut_tail_call_of(_succeed)((inp.buf[start - inp.base:pos - inp.base], x), inp, pos, rest)  #223 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #224 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #224 (line in Coconut source)
                if TYPE_CHECKING:  #224 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #224 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #224 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #224 (line in Coconut source)
                    func = _coconut_sentinel  #224 (line in Coconut source)
                    rest = _coconut_sentinel  #224 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #224 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_case_match_to_3[0]  #224 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_3[1]  #224 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #224 (line in Coconut source)
                if _coconut_case_match_check_3:  #224 (line in Coconut source)
                    func = _coconut_match_set_name_func  #224 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #224 (line in Coconut source)
                if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #224 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (func, rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #224 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #224 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asParser(func(x)), inp, pos, rest)  #225 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #226 (line in Coconut source)
            return Done(inp.buf[pos - inp.base:], x)  #227 (line in Coconut source)
        return None  #216 (line in Coconut source)

_coconut_recursive_func_2 = _succeed  #216 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_succeed)  #216 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _give_up(contexts: T.List[str], msg: str, inp: _Input, pos: int, frames: T.Any) -> IResult:  #230 (line in Coconut source)
    while True:  #230 (line in Coconut source)
        _coconut_case_match_to_4 = frames  #231 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #232 (line in Coconut source)
            _coconut_match_set_name_second = _coconut_sentinel  #232 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #232 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #232 (line in Coconut source)
            second = _coconut_sentinel  #232 (line in Coconut source)
            start = _coconut_sentinel  #232 (line in Coconut source)
            rest = _coconut_sentinel  #232 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #232 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_case_match_to_4[0]  #232 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_4[1]  #232 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_37, _Or):  #232 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is _Or and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, _Or, '_Or', 2)  #232 (line in Coconut source)
                if _coconut_match_temp_38 is not None:  #232 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_38[0]  #232 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_38[1]  #232 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #232 (line in Coconut source)
        if _coconut_case_match_check_4:  #232 (line in Coconut source)
            second = _coconut_match_set_name_second  #232 (line in Coconut source)
            start = _coconut_match_set_name_start  #232 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #232 (line in Coconut source)
        if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #232 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Or(second, start), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #232 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #232 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asParser(second), inp, start, rest)  #233 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #234 (line in Coconut source)
            if not TYPE_CHECKING:  #234 (line in Coconut source)
                _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_4) if (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence)) else -1  #234 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #234 (line in Coconut source)
                if TYPE_CHECKING:  #234 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #234 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #234 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #234 (line in Coconut source)
                    name = _coconut_sentinel  #234 (line in Coconut source)
                    rest = _coconut_sentinel  #234 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #234 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_case_match_to_4[0]  #234 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_4[1]  #234 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, _Name):  #234 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is _Name and _coconut.len(_coconut_match_temp_39) == 1 else _coconut_match_data_fields(_coconut_match_temp_39, _Name, '_Name', 1)  #234 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #234 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_40[0]  #234 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #234 (line in Coconut source)
                if _coconut_case_match_check_4:  #234 (line in Coconut source)
                    name = _coconut_match_set_name_name  #234 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #234 (line in Coconut source)
                if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #234 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_Name(name), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #234 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #234 (line in Coconut source)
                try:  #235 (line in Coconut source)
                    _coconut_tre_check_0 = _give_up is _coconut_recursive_func_3  #235 (line in Coconut source)
                except _coconut.NameError:  #235 (line in Coconut source)
                    _coconut_tre_check_0 = False  #235 (line in Coconut source)
                if _coconut_tre_check_0:  #235 (line in Coconut source)
                    (contexts, msg, inp, pos, frames,) = ([name,] + contexts, msg, inp, pos, rest,)  #235 (line in Coconut source)
                    continue  #235 (line in Coconut source)
                else:  #235 (line in Coconut source)
                    return _coconut_tail_call_of(_give_up)([name,] + contexts, msg, inp, pos, rest)  #235 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #236 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #236 (line in Coconut source)
                if TYPE_CHECKING:  #236 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #236 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #236 (line in Coconut source)
                    rest = _coconut_sentinel  #236 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #236 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_4[1]  #236 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #236 (line in Coconut source)
                if _coconut_case_match_check_4:  #236 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #236 (line in Coconut source)
                if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #236 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #236 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #236 (line in Coconut source)
                try:  #237 (line in Coconut source)
                    _coconut_tre_check_0 = _give_up is _coconut_recursive_func_3  #237 (line in Coconut source)
                except _coconut.NameError:  #237 (line in Coconut source)
                    _coconut_tre_check_0 = False  #237 (line in Coconut source)
                if _coconut_tre_check_0:  #237 (line in Coconut source)
                    (contexts, msg, inp, pos, frames,) = (contexts, msg, inp, pos, rest,)  #237 (line in Coconut source)
                    continue  #237 (line in Coconut source)
                else:  #237 (line in Coconut source)
                    return _coconut_tail_call_of(_give_up)(contexts, msg, inp, pos, rest)  #237 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #238 (line in Coconut source)
            return Fail(inp.buf[pos - inp.base:], contexts, msg)  #239 (line in Coconut source)
        return None  #230 (line in Coconut source)

_coconut_recursive_func_3 = _give_up  #230 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_give_up)  #230 (line in Coconut source)


_nullParser: Parser[None] = Parser(_Return(None))  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)


# Running parsers:


@_coconut_tco  #248 (line in Coconut source)
def parse(p: Parser[T.Any], s: _coconut.typing.Union[str, bytes]) -> IResult:  #248 (line in Coconut source)
    """
    parse :: Parser a -> i -> Result a
    -- runs a parser on the first piece of its input; give the Partial that
    --  it returns the next one with feed, or an empty one at the end
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asParser(p), _Input(s, 0, False), 0, ())  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #248 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #257 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def parseOnly(p: Parser[_coconut_typevar_A_1], s: _coconut.typing.Union[str, bytes]) -> Either[str, _coconut_typevar_A_1]:  #257 (line in Coconut source)
    """
    parseOnly :: Parser a -> i -> Either String a
    -- runs a parser on all of its input. It doesn't have to read all of it:
    --  end the parser with endOfInput to make sure that it does.
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(eitherResult)(_run(asParser(p), _Input(s, 0, True), 0, ()))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseOnly)  #257 (line in Coconut source)


if TYPE_CHECKING:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def feed(result: IResult, s: _coconut.typing.Union[str, bytes]) -> IResult:  #266 (line in Coconut source)
        """
    feed :: Monoid i => IResult i r -> i -> IResult i r
    -- gives a result more input, which is empty at the end of the input
    """  #266 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #266 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(result: IResult, s: _coconut.typing.Union[str, bytes]) -> None:  #266 (line in Coconut source)
        if _coconut.isinstance(result, Partial) or _coconut.isinstance(result, Done) or _coconut.isinstance(result, Fail):  #266 (line in Coconut source)
            pass  #266 (line in Coconut source)
        else:  #266 (line in Coconut source)
            _coconut.match_must_be_total(result)  #266 (line in Coconut source)

else:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    @_coconut_match_params('1 result, s', {"result": 'IResult', "s": '_coconut.typing.Union[str, bytes]', "return": 'IResult'})  #270 (line in Coconut source)
    def feed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)
        """
    feed :: Monoid i => IResult i r -> i -> IResult i r
    -- gives a result more input, which is empty at the end of the input
    """  #266 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #266 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

        if TYPE_CHECKING:  #266 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #266 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #266 (line in Coconut source)
        if not _coconut_match_check_2:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_sentinel  #272 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #272 (line in Coconut source)
                resume = _coconut_sentinel  #272 (line in Coconut source)
                s = _coconut_sentinel  #272 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #272 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Partial):  #272 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Partial and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, Partial, 'Partial', 1)  #272 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_42  #272 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #272 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_43[0]  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_2 = True  #272 (line in Coconut source)
            if _coconut_match_check_2:  #272 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #272 (line in Coconut source)
                s = _coconut_match_set_name_s  #272 (line in Coconut source)

                return _coconut_tail_call_of(resume)(s)  #272 (line in Coconut source)

        if not _coconut_match_check_2:  #273 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #273 (line in Coconut source)
            if TYPE_CHECKING:  #273 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #273 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #273 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #273 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #273 (line in Coconut source)
                rest = _coconut_sentinel  #273 (line in Coconut source)
                x = _coconut_sentinel  #273 (line in Coconut source)
                s = _coconut_sentinel  #273 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #273 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #273 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Done):  #273 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is Done and _coconut.len(_coconut_match_temp_44) == 2 else _coconut_match_data_fields(_coconut_match_temp_44, Done, 'Done', 2)  #273 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_45  #273 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #273 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_46[0]  #273 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_46[1]  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_2 = True  #273 (line in Coconut source)
            if _coconut_match_check_2:  #273 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #273 (line in Coconut source)
                x = _coconut_match_set_name_x  #273 (line in Coconut source)
                s = _coconut_match_set_name_s  #273 (line in Coconut source)

                return Done(rest + s, x)  #273 (line in Coconut source)

        if not _coconut_match_check_2:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #274 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_set_name_contexts = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #274 (line in Coconut source)
                rest = _coconut_sentinel  #274 (line in Coconut source)
                contexts = _coconut_sentinel  #274 (line in Coconut source)
                msg = _coconut_sentinel  #274 (line in Coconut source)
                s = _coconut_sentinel  #274 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #274 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Fail):  #274 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Fail and _coconut.len(_coconut_match_temp_47) == 3 else _coconut_match_data_fields(_coconut_match_temp_47, Fail, 'Fail', 3)  #274 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_48  #274 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #274 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_49[0]  #274 (line in Coconut source)
                        _coconut_match_set_name_contexts = _coconut_match_temp_49[1]  #274 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_49[2]  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_2 = True  #274 (line in Coconut source)
            if _coconut_match_check_2:  #274 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #274 (line in Coconut source)
                contexts = _coconut_match_set_name_contexts  #274 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #274 (line in Coconut source)
                s = _coconut_match_set_name_s  #274 (line in Coconut source)

                return Fail(rest + s, contexts, msg)  #274 (line in Coconut source)



        if _coconut_match_check_2 is False:  #266 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def feed:', _coconut_match_args, _coconut_match_kwargs)  #266 (line in Coconut source)




@_coconut_tco  #277 (line in Coconut source)
def parseWith(refill: T.Any, p: Parser[T.Any], s: _coconut.typing.Union[str, bytes]) -> T.Any:  #277 (line in Coconut source)
    """
    parseWith :: Monad m => m i -> Parser a -> i -> m (Result a)
    -- runs refill for another piece of input whenever it's needed, which
    --  should give an empty one at the end
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(_refilled)(refill, parse(p, s))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseWith)  #277 (line in Coconut source)


if TYPE_CHECKING:  #286 (line in Coconut source)
    @_coconut_tco  #286 (line in Coconut source)
    def _refilled(refill: T.Any, result: IResult) -> T.Any:  #286 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #286 (line in Coconut source)
else:  #286 (line in Coconut source)
    @_coconut_tco  #286 (line in Coconut source)
    @_coconut_match_params('0 refill, result', {"refill": 'T.Any', "result": 'IResult', "return": 'T.Any'})  #287 (line in Coconut source)
    def _refilled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #286 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #286 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #286 (line in Coconut source)

        if TYPE_CHECKING:  #286 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #286 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #286 (line in Coconut source)
        if not _coconut_match_check_3:  #288 (line in Coconut source)
            if TYPE_CHECKING:  #288 (line in Coconut source)
                _coconut_match_set_name_refill = _coconut_sentinel  #288 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_sentinel  #288 (line in Coconut source)
                refill = _coconut_sentinel  #288 (line in Coconut source)
                resume = _coconut_sentinel  #288 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("refill" not in _coconut_match_kwargs):  #288 (line in Coconut source)
                _coconut_match_set_name_refill = _coconut_match_args[0]  #288 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #288 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Partial):  #288 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is Partial and _coconut.len(_coconut_match_temp_50) == 1 else _coconut_match_data_fields(_coconut_match_temp_50, Partial, 'Partial', 1)  #288 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #288 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_51[0]  #288 (line in Coconut source)
                        if not _coconut_match_kwargs:  #288 (line in Coconut source)
                            _coconut_match_check_3 = True  #288 (line in Coconut source)
            if _coconut_match_check_3:  #288 (line in Coconut source)
                refill = _coconut_match_set_name_refill  #288 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #288 (line in Coconut source)

                return _coconut_tail_call_of((bind))(refill, (_coconut_base_compose(resume, (_coconut_partial(_refilled, refill), 0, False))))  #288 (line in Coconut source)

        if not _coconut_match_check_3:  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #289 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #289 (line in Coconut source)
                result = _coconut_sentinel  #289 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #289 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_52  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_3 = True  #289 (line in Coconut source)
            if _coconut_match_check_3:  #289 (line in Coconut source)
                result = _coconut_match_set_name_result  #289 (line in Coconut source)

                return _coconut_tail_call_of(pure)(result)  #289 (line in Coconut source)



        if _coconut_match_check_3 is False:  #286 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _refilled:', _coconut_match_args, _coconut_match_kwargs)  #286 (line in Coconut source)




@_coconut_tco  #292 (line in Coconut source)
def parseTest(p: Parser[T.Any], s: _coconut.typing.Union[str, bytes]) -> IO[Unit]:  #292 (line in Coconut source)
    """
    parseTest :: Show a => Parser a -> i -> IO ()
    -- prints the result of a parser
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(print)(parse(p, s))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #292 (line in Coconut source)


if TYPE_CHECKING:  #300 (line in Coconut source)
    @_coconut_tco  #300 (line in Coconut source)
    def maybeResult(result: IResult) -> Maybe[T.Any]:  #300 (line in Coconut source)
        """
    maybeResult :: Result r -> Maybe r
    -- (a Partial counts as a failure)
    """  #300 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #300 (line in Coconut source)
else:  #300 (line in Coconut source)
    @_coconut_tco  #300 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'IResult', "return": 'Maybe[T.Any]'})  #304 (line in Coconut source)
    def maybeResult(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #300 (line in Coconut source)
        """
    maybeResult :: Result r -> Maybe r
    -- (a Partial counts as a failure)
    """  #300 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #300 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #300 (line in Coconut source)

        if TYPE_CHECKING:  #300 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #300 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #300 (line in Coconut source)
        if not _coconut_match_check_4:  #306 (line in Coconut source)
            if TYPE_CHECKING:  #306 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #306 (line in Coconut source)
                x = _coconut_sentinel  #306 (line in Coconut source)
            if _coconut_match_args_len == 1:  #306 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Done):  #306 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is Done and _coconut.len(_coconut_match_temp_53) == 2 else _coconut_match_data_fields(_coconut_match_temp_53, Done, 'Done', 2)  #306 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #306 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_54[1]  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_4 = True  #306 (line in Coconut source)
            if _coconut_match_check_4:  #306 (line in Coconut source)
                x = _coconut_match_set_name_x  #306 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #306 (line in Coconut source)

        if not _coconut_match_check_4:  #307 (line in Coconut source)
            if TYPE_CHECKING:  #307 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #307 (line in Coconut source)
            if _coconut_match_args_len == 1:  #307 (line in Coconut source)
                if not _coconut_match_kwargs:  #307 (line in Coconut source)
                    _coconut_match_check_4 = True  #307 (line in Coconut source)
            if _coconut_match_check_4:  #307 (line in Coconut source)

                return nothing  #307 (line in Coconut source)



        if _coconut_match_check_4 is False:  #300 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybeResult:', _coconut_match_args, _coconut_match_kwargs)  #300 (line in Coconut source)




if TYPE_CHECKING:  #310 (line in Coconut source)
    @_coconut_tco  #310 (line in Coconut source)
    def eitherResult(result: IResult) -> Either[str, T.Any]:  #310 (line in Coconut source)
        """
    eitherResult :: Result r -> Either String r
    -- (a Partial counts as a failure)
    """  #310 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #310 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(result: IResult) -> None:  #310 (line in Coconut source)
        if _coconut.isinstance(result, Done) or _coconut.isinstance(result, Fail) or _coconut.isinstance(result, Partial):  #310 (line in Coconut source)
            pass  #310 (line in Coconut source)
        else:  #310 (line in Coconut source)
            _coconut.match_must_be_total(result)  #310 (line in Coconut source)

else:  #310 (line in Coconut source)
    @_coconut_tco  #310 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'IResult', "return": 'Either[str, T.Any]'})  #314 (line in Coconut source)
    def eitherResult(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #310 (line in Coconut source)
        """
    eitherResult :: Result r -> Either String r
    -- (a Partial counts as a failure)
    """  #310 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #310 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #310 (line in Coconut source)

        if TYPE_CHECKING:  #310 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #310 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #310 (line in Coconut source)
        if not _coconut_match_check_5:  #316 (line in Coconut source)
            if TYPE_CHECKING:  #316 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #316 (line in Coconut source)
                x = _coconut_sentinel  #316 (line in Coconut source)
            if _coconut_match_args_len == 1:  #316 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #316 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Done):  #316 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is Done and _coconut.len(_coconut_match_temp_55) == 2 else _coconut_match_data_fields(_coconut_match_temp_55, Done, 'Done', 2)  #316 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #316 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_56[1]  #316 (line in Coconut source)
                        if not _coconut_match_kwargs:  #316 (line in Coconut source)
                            _coconut_match_check_5 = True  #316 (line in Coconut source)
            if _coconut_match_check_5:  #316 (line in Coconut source)
                x = _coconut_match_set_name_x  #316 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #316 (line in Coconut source)

        if not _coconut_match_check_5:  #317 (line in Coconut source)
            if TYPE_CHECKING:  #317 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #317 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #317 (line in Coconut source)
                msg = _coconut_sentinel  #317 (line in Coconut source)
            if _coconut_match_args_len == 1:  #317 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #317 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Fail):  #317 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is Fail and _coconut.len(_coconut_match_temp_57) == 3 else _coconut_match_data_fields(_coconut_match_temp_57, Fail, 'Fail', 3)  #317 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #317 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_temp_58[1]  #317 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_58[2]  #317 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 0):  #317 (line in Coconut source)
                            if not _coconut_match_kwargs:  #317 (line in Coconut source)
                                _coconut_match_check_5 = True  #317 (line in Coconut source)
            if _coconut_match_check_5:  #317 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #317 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #317 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def eitherResult:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #317 (line in Coconut source)

                return _coconut_tail_call_of(Left)(msg)  #317 (line in Coconut source)

        if not _coconut_match_check_5:  #318 (line in Coconut source)
            if TYPE_CHECKING:  #318 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #318 (line in Coconut source)
                _coconut_match_set_name_contexts = _coconut_sentinel  #318 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #318 (line in Coconut source)
                contexts = _coconut_sentinel  #318 (line in Coconut source)
                msg = _coconut_sentinel  #318 (line in Coconut source)
            if _coconut_match_args_len == 1:  #318 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #318 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Fail):  #318 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is Fail and _coconut.len(_coconut_match_temp_60) == 3 else _coconut_match_data_fields(_coconut_match_temp_60, Fail, 'Fail', 3)  #318 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #318 (line in Coconut source)
                        _coconut_match_set_name_contexts = _coconut_match_temp_61[1]  #318 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_61[2]  #318 (line in Coconut source)
                        if not _coconut_match_kwargs:  #318 (line in Coconut source)
                            _coconut_match_check_5 = True  #318 (line in Coconut source)
            if _coconut_match_check_5:  #318 (line in Coconut source)
                contexts = _coconut_match_set_name_contexts  #318 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #318 (line in Coconut source)

                return _coconut_tail_call_of(Left)(" > ".join(contexts) + ": " + msg)  #318 (line in Coconut source)

        if not _coconut_match_check_5:  #319 (line in Coconut source)
            if TYPE_CHECKING:  #319 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #319 (line in Coconut source)
            if _coconut_match_args_len == 1:  #319 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #319 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, Partial):  #319 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is Partial and _coconut.len(_coconut_match_temp_62) == 1 else _coconut_match_data_fields(_coconut_match_temp_62, Partial, 'Partial', 1)  #319 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #319 (line in Coconut source)
                        if not _coconut_match_kwargs:  #319 (line in Coconut source)
                            _coconut_match_check_5 = True  #319 (line in Coconut source)
            if _coconut_match_check_5:  #319 (line in Coconut source)

                return _coconut_tail_call_of(Left)("Result: incomplete input")  #319 (line in Coconut source)



        if _coconut_match_check_5 is False:  #310 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherResult:', _coconut_match_args, _coconut_match_kwargs)  #310 (line in Coconut source)




if TYPE_CHECKING:  #322 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    def compareResults(result1: IResult, result2: IResult) -> Maybe[bool]:  #322 (line in Coconut source)
        """
    compareResults :: (Eq i, Eq r) => IResult i r -> IResult i r -> Maybe Bool
    -- whether two results are the same, or Nothing for two Partials
    """  #322 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #322 (line in Coconut source)
else:  #322 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    @_coconut_match_params('0 result1, result2', {"result1": 'IResult', "result2": 'IResult', "return": 'Maybe[bool]'})  #326 (line in Coconut source)
    def compareResults(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #322 (line in Coconut source)
        """
    compareResults :: (Eq i, Eq r) => IResult i r -> IResult i r -> Maybe Bool
    -- whether two results are the same, or Nothing for two Partials
    """  #322 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #322 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #322 (line in Coconut source)

        if TYPE_CHECKING:  #322 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #322 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #322 (line in Coconut source)
        if not _coconut_match_check_6:  #328 (line in Coconut source)
            if _coconut_match_args_len == 2:  #328 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #328 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1]  #328 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_64, Partial)) and (_coconut.isinstance(_coconut_match_temp_65, Partial)):  #328 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is Partial and _coconut.len(_coconut_match_temp_64) == 1 else _coconut_match_data_fields(_coconut_match_temp_64, Partial, 'Partial', 1)  #328 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is Partial and _coconut.len(_coconut_match_temp_65) == 1 else _coconut_match_data_fields(_coconut_match_temp_65, Partial, 'Partial', 1)  #328 (line in Coconut source)
                    if (_coconut_match_temp_66 is not None) and (_coconut_match_temp_67 is not None):  #328 (line in Coconut source)
                        if not _coconut_match_kwargs:  #328 (line in Coconut source)
                            _coconut_match_check_6 = True  #328 (line in Coconut source)
            if _coconut_match_check_6:  #328 (line in Coconut source)

                return nothing  #328 (line in Coconut source)

        if not _coconut_match_check_6:  #329 (line in Coconut source)
            if TYPE_CHECKING:  #329 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #329 (line in Coconut source)
                _coconut_match_set_name_result1 = _coconut_sentinel  #329 (line in Coconut source)
                _coconut_match_set_name_result2 = _coconut_sentinel  #329 (line in Coconut source)
                result1 = _coconut_sentinel  #329 (line in Coconut source)
                result2 = _coconut_sentinel  #329 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("result1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("result2" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result1")  #329 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result2")  #329 (line in Coconut source)
                _coconut_match_set_name_result1 = _coconut_match_temp_68  #329 (line in Coconut source)
                _coconut_match_set_name_result2 = _coconut_match_temp_69  #329 (line in Coconut source)
                if not _coconut_match_kwargs:  #329 (line in Coconut source)
                    _coconut_match_check_6 = True  #329 (line in Coconut source)
            if _coconut_match_check_6:  #329 (line in Coconut source)
                result1 = _coconut_match_set_name_result1  #329 (line in Coconut source)
                result2 = _coconut_match_set_name_result2  #329 (line in Coconut source)

                return _coconut_tail_call_of(Just)(result1 == result2)  #329 (line in Coconut source)


# Reading input. A step that needs more gives itself to go on with, or a
#  version of itself that remembers what it's looked at already.



        if _coconut_match_check_6 is False:  #322 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def compareResults:', _coconut_match_args, _coconut_match_kwargs)  #322 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #336 (line in Coconut source)

def _reader(step: T.Any) -> Parser[_coconut_typevar_A_2]:  #336 (line in Coconut source)
    return Parser(_Read(step))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reader)  #336 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def _take_if(pred: _coconut.typing.Callable[[T.Any], bool], msg: str, convert: _coconut.typing.Callable[[T.Any], T.Any], buf: T.Any, start: int, done: bool) -> T.Any:  #339 (line in Coconut source)
    if start >= len(buf):  #340 (line in Coconut source)
        return _coconut_partial(_take_if, pred, msg, convert)  #341 (line in Coconut source)
    x = convert(buf[start])  #342 (line in Coconut source)
    if pred(x):  #343 (line in Coconut source)
        return _coconut_tail_call_of(Right)((x, start + 1))  #343 (line in Coconut source)
    return _coconut_tail_call_of(Left)(msg)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_if)  #339 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def _element(pred: _coconut.typing.Callable[[T.Any], bool], name: str, convert: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Parser[T.Any]:  #346 (line in Coconut source)
    """The next character or byte, if pred holds for what convert makes of it."""  #347 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(_take_if, pred, "Failed reading: " + name, convert))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_element)  #346 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def satisfyElem(pred: _coconut.typing.Callable[[T.Any], bool]) -> Parser[T.Any]:  #351 (line in Coconut source)
    """
    satisfyElem :: Chunk t => (ChunkElem t -> Bool) -> Parser t (ChunkElem t)
    -- the next character of a str, or the next byte (as an int) of bytes
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(_take_if, pred, "satisfyElem", ident))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfyElem)  #351 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def _peek(convert: _coconut.typing.Callable[[T.Any], T.Any], buf: T.Any, start: int, done: bool) -> T.Any:  #359 (line in Coconut source)
    if start < len(buf):  #361 (line in Coconut source)
        return _coconut_tail_call_of(Right)((Just(convert(buf[start])), start))  #361 (line in Coconut source)
    if done:  #362 (line in Coconut source)
        return _coconut_tail_call_of(Right)((nothing, start))  #362 (line in Coconut source)
    return _coconut_partial(_peek, convert)  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_peek)  #359 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def _peek_now(convert: _coconut.typing.Callable[[T.Any], T.Any], buf: T.Any, start: int, done: bool) -> T.Any:  #367 (line in Coconut source)
    if start < len(buf):  #368 (line in Coconut source)
        return _coconut_tail_call_of(Right)((convert(buf[start]), start))  #368 (line in Coconut source)
    return _coconut_partial(_peek_now, convert)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_peek_now)  #367 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def _take_step(n: int, buf: T.Any, start: int, done: bool) -> T.Any:  #371 (line in Coconut source)
    if start + n <= len(buf):  #372 (line in Coconut source)
        return _coconut_tail_call_of(Right)((buf[start:start + n], start + n))  #372 (line in Coconut source)
    return _Wait(n, _coconut_partial(_take_step, n))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_step)  #371 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def take(n: int) -> Parser[T.Any]:  #375 (line in Coconut source)
    """
    take :: Int -> Parser i
    -- exactly n characters or bytes
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(_take_step, max(n, 0)))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #375 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def _string_step(s: T.Any, buf: T.Any, start: int, done: bool) -> T.Any:  #383 (line in Coconut source)
    found = buf[start:start + len(s)]  #384 (line in Coconut source)
    if found == s:  #385 (line in Coconut source)
        return _coconut_tail_call_of(Right)((found, start + len(s)))  #386 (line in Coconut source)
    if len(found) < len(s) and s.startswith(found):  #387 (line in Coconut source)
        return _coconut_partial(_string_step, s)  #387 (line in Coconut source)
    return _coconut_tail_call_of(Left)("string")  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string_step)  #383 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", 'str', 'bytes', infer_variance=True)  #390 (line in Coconut source)

@_coconut_tco  #390 (line in Coconut source)
def string(s: _coconut_typevar_S_0) -> Parser[_coconut_typevar_S_0]:  #390 (line in Coconut source)
    """
    string :: i -> Parser i
    -- s itself; if it isn't there, none of the input is read
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(_string_step, s))  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #390 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def _span_end(pred: _coconut.typing.Callable[[T.Any], bool], buf: T.Any, i: int) -> int:  #398 (line in Coconut source)
    while True:  #398 (line in Coconut source)
        if i >= len(buf) or not pred(buf[i]):  #399 (line in Coconut source)
            return i  #400 (line in Coconut source)
        try:  #401 (line in Coconut source)
            _coconut_tre_check_0 = _span_end is _coconut_recursive_func_4  #401 (line in Coconut source)
        except _coconut.NameError:  #401 (line in Coconut source)
            _coconut_tre_check_0 = False  #401 (line in Coconut source)
        if _coconut_tre_check_0:  #401 (line in Coconut source)
            (pred, buf, i,) = (pred, buf, i + 1,)  #401 (line in Coconut source)
            continue  #401 (line in Coconut source)
        else:  #401 (line in Coconut source)
            return _coconut_tail_call_of(_span_end)(pred, buf, i + 1)  #401 (line in Coconut source)
        return None  #398 (line in Coconut source)


_coconut_recursive_func_4 = _span_end  #398 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span_end)  #398 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def _span(pred: _coconut.typing.Callable[[T.Any], bool], least: int, msg: str, seen: int, buf: T.Any, start: int, done: bool) -> T.Any:  #404 (line in Coconut source)
    """The longest run for which pred holds, the first seen elements of which are known to be in it."""  #405 (line in Coconut source)
    end = _span_end(pred, buf, start + seen)  #406 (line in Coconut source)
    if end == len(buf) and not done:  #407 (line in Coconut source)
        return _coconut_partial(_span, pred, least, msg, end - start)  #408 (line in Coconut source)
    if end - start >= least:  #409 (line in Coconut source)
        return _coconut_tail_call_of(Right)((buf[start:end], end))  #410 (line in Coconut source)
    return _coconut_tail_call_of(Left)("not enough input" if end == len(buf) else msg)  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span)  #404 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def _take_while(pred: _coconut.typing.Callable[[T.Any], bool]) -> Parser[T.Any]:  #414 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(_span, pred, 0, "", 0))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_while)  #414 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def _take_while1(pred: _coconut.typing.Callable[[T.Any], bool]) -> Parser[T.Any]:  #417 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(_span, pred, 1, "Failed reading: takeWhile1", 0))  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_while1)  #417 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def _including(pred: _coconut.typing.Callable[[T.Any], bool], seen: int, buf: T.Any, start: int, done: bool) -> T.Any:  #420 (line in Coconut source)
    end = _span_end(pred, buf, start + seen)  #421 (line in Coconut source)
    if end < len(buf):  #422 (line in Coconut source)
        return _coconut_tail_call_of(Right)((buf[start:end + 1], end + 1))  #423 (line in Coconut source)
    if done:  #424 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Failed reading: takeWhileIncluding reached end of input")  #424 (line in Coconut source)
    return _coconut_partial(_including, pred, end - start)  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_including)  #420 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def _scan(func: _coconut.typing.Callable[[T.Any, T.Any], Maybe[T.Any]], state: T.Any, seen: int, buf: T.Any, start: int, done: bool) -> T.Any:  #427 (line in Coconut source)
    while True:  #427 (line in Coconut source)
        if start + seen == len(buf):  #428 (line in Coconut source)
            if done:  #429 (line in Coconut source)
                return _coconut_tail_call_of(Right)(((buf[start:], state), len(buf)))  #429 (line in Coconut source)
            return _coconut_partial(_scan, func, state, seen)  #429 (line in Coconut source)
        _coconut_case_match_to_5 = func(state, buf[start + seen])  #430 (line in Coconut source)
        _coconut_case_match_check_5 = False  # type: _coconut.bool  #431 (line in Coconut source)
        if TYPE_CHECKING:  #431 (line in Coconut source)
            _coconut_match_set_name_new_state = _coconut_sentinel  #431 (line in Coconut source)
            new_state = _coconut_sentinel  #431 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Just):  #431 (line in Coconut source)
            _coconut_match_temp_70 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #431 (line in Coconut source)
            if _coconut_match_temp_70 is not None:  #431 (line in Coconut source)
                _coconut_match_set_name_new_state = _coconut_match_temp_70[0]  #431 (line in Coconut source)
                _coconut_case_match_check_5 = True  #431 (line in Coconut source)
        if _coconut_case_match_check_5:  #431 (line in Coconut source)
            new_state = _coconut_match_set_name_new_state  #431 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #431 (line in Coconut source)
            try:  #432 (line in Coconut source)
                _coconut_tre_check_0 = _scan is _coconut_recursive_func_5  #432 (line in Coconut source)
            except _coconut.NameError:  #432 (line in Coconut source)
                _coconut_tre_check_0 = False  #432 (line in Coconut source)
            if _coconut_tre_check_0:  #432 (line in Coconut source)
                (func, state, seen, buf, start, done,) = (func, new_state, seen + 1, buf, start, done,)  #432 (line in Coconut source)
                continue  #432 (line in Coconut source)
            else:  #432 (line in Coconut source)
                return _coconut_tail_call_of(_scan)(func, new_state, seen + 1, buf, start, done)  #432 (line in Coconut source)

        if _coconut_case_match_check_5 is False:  #433 (line in Coconut source)
            return _coconut_tail_call_of(Right)(((buf[start:start + seen], state), start + seen))  #434 (line in Coconut source)
        return None  #427 (line in Coconut source)

_coconut_recursive_func_5 = _scan  #427 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scan)  #427 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def _scanner(state: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], Maybe[T.Any]]) -> Parser[(_coconut.typing.Tuple[T.Any, T.Any])]:  #437 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(_scan, func, state, 0))  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scanner)  #437 (line in Coconut source)


@_coconut_tco  #441 (line in Coconut source)
def _rest(buf: T.Any, start: int, done: bool) -> T.Any:  #441 (line in Coconut source)
    if done:  #442 (line in Coconut source)
        return _coconut_tail_call_of(Right)((buf[start:], len(buf)))  #442 (line in Coconut source)
    return _Wait(float("inf"), _rest)  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rest)  #441 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def _chunk(buf: T.Any, start: int, done: bool) -> T.Any:  #446 (line in Coconut source)
    if start < len(buf):  #447 (line in Coconut source)
        return _coconut_tail_call_of(Right)((Just(buf[start:]), start))  #447 (line in Coconut source)
    if done:  #447 (line in Coconut source)
        return _coconut_tail_call_of(Right)((nothing, start))  #447 (line in Coconut source)
    return _chunk  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk)  #446 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def _end(buf: T.Any, start: int, done: bool) -> T.Any:  #450 (line in Coconut source)
    if start < len(buf):  #451 (line in Coconut source)
        return _coconut_tail_call_of(Left)("endOfInput")  #451 (line in Coconut source)
    if done:  #451 (line in Coconut source)
        return _coconut_tail_call_of(Right)(((), start))  #451 (line in Coconut source)
    return _end  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end)  #450 (line in Coconut source)


@_coconut_tco  #454 (line in Coconut source)
def _at_end(buf: T.Any, start: int, done: bool) -> T.Any:  #454 (line in Coconut source)
    if start < len(buf) or done:  #455 (line in Coconut source)
        return _coconut_tail_call_of(Right)((start == len(buf), start))  #455 (line in Coconut source)
    return _at_end  #455 (line in Coconut source)


#: endOfInput :: Chunk t => Parser t ()
#: -- succeeds only if there's no more input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_end)  #454 (line in Coconut source)


endOfInput: Parser[Unit] = _reader(_end)  #460 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #460 (line in Coconut source)

#: atEnd :: Chunk t => Parser t Bool
#: -- whether there's no more input
atEnd: Parser[bool] = _reader(_at_end)  #464 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #464 (line in Coconut source)


# Combinators:


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #470 (line in Coconut source)

def match_(p: Parser[_coconut_typevar_A_3]) -> Parser[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_3])]:  #470 (line in Coconut source)
    """
    match :: Parser a -> Parser (i, a)
    -- p's result, after the input that it read
    """  #474 (line in Coconut source)
    return Parser(_Match(p))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match_)  #470 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #478 (line in Coconut source)

def lookAhead(p: Parser[_coconut_typevar_A_4]) -> Parser[_coconut_typevar_A_4]:  #478 (line in Coconut source)
    """
    lookAhead :: Parser i a -> Parser i a
    -- runs p without reading any input
    """  #482 (line in Coconut source)
    return Parser(_LookAhead(p))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAhead)  #478 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #486 (line in Coconut source)

def lazy(thunk: _coconut.typing.Callable[[], Parser[_coconut_typevar_A_5]]) -> Parser[_coconut_typevar_A_5]:  #486 (line in Coconut source)
    """
    lazy :: (() -> Parser i a) -> Parser i a
    -- the parser that thunk() returns, built only when it runs, for grammars
    --  that refer to themselves:
    --
    --      value = lazy(() => number <|> between_brackets(value))
    """  #493 (line in Coconut source)
    return Parser(Bind(_nullParser, lambda _: thunk()))  #494 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazy)  #486 (line in Coconut source)


def _coconut_op_U3c_U3f_U3e(p: Parser[T.Any], name: str) -> Parser[T.Any]:  #500 (line in Coconut source)
    """
    (<?>) :: Parser i a -> String -> Parser i a
    -- says what p parses, for error messages
    """  #504 (line in Coconut source)
    return Parser(_Named(name, p))  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #500 (line in Coconut source)


def _class_members(spec: str) -> T.FrozenSet[str]:  #508 (line in Coconut source)
    return frozenset(_expanded(spec, ()))  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_class_members)  #508 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def _expanded(spec: str, chars: T.Tuple[str, ...]) -> T.Tuple[str, ...]:  #511 (line in Coconut source)
    while True:  #511 (line in Coconut source)
        if len(spec) >= 3 and spec[1] == "-":  #512 (line in Coconut source)
            try:  #513 (line in Coconut source)
                _coconut_tre_check_0 = _expanded is _coconut_recursive_func_6  #513 (line in Coconut source)
            except _coconut.NameError:  #513 (line in Coconut source)
                _coconut_tre_check_0 = False  #513 (line in Coconut source)
            if _coconut_tre_check_0:  #513 (line in Coconut source)
                (spec, chars,) = (spec[3:], (*chars, *map(chr, range(ord(spec[0]), ord(spec[2]) + 1))),)  #513 (line in Coconut source)
                continue  #513 (line in Coconut source)
            else:  #513 (line in Coconut source)
                return _coconut_tail_call_of(_expanded)(spec[3:], (*chars, *map(chr, range(ord(spec[0]), ord(spec[2]) + 1))))  #513 (line in Coconut source)

        if spec:  #514 (line in Coconut source)
            try:  #514 (line in Coconut source)
                _coconut_tre_check_0 = _expanded is _coconut_recursive_func_6  #514 (line in Coconut source)
            except _coconut.NameError:  #514 (line in Coconut source)
                _coconut_tre_check_0 = False  #514 (line in Coconut source)
            if _coconut_tre_check_0:  #514 (line in Coconut source)
                (spec, chars,) = (spec[1:], (*chars, spec[0]),)  #514 (line in Coconut source)
                continue  #514 (line in Coconut source)
            else:  #514 (line in Coconut source)
                return _coconut_tail_call_of(_expanded)(spec[1:], (*chars, spec[0]))  #514 (line in Coconut source)
        return chars  #514 (line in Coconut source)
        return None  #511 (line in Coconut source)






_coconut_recursive_func_6 = _expanded  #511 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expanded)  #511 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def _number_step(syntax: T.Any, unfinished: T.Any, buf: T.Any, start: int, done: bool) -> T.Any:  #521 (line in Coconut source)
    if not done and unfinished.match(buf, start):  #522 (line in Coconut source)
        return _coconut_partial(_number_step, syntax, unfinished)  #523 (line in Coconut source)
    m = syntax.match(buf, start)  #524 (line in Coconut source)
    if m is None:  #525 (line in Coconut source)
        return _coconut_tail_call_of(Left)("not enough input" if start == len(buf) else "Failed reading: takeWhile1")  #526 (line in Coconut source)
    return _coconut_tail_call_of(Right)((m.groups(""), m.end()))  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_step)  #521 (line in Coconut source)


_syntax = r"([0-9]+)(?:\.([0-9]*))?(?:[eE]([+-]?[0-9]+))?"  #530 (line in Coconut source)
_unfinished = r"[0-9]*(?:\.[0-9]*)?(?:[eE][+-]?[0-9]*)?\Z"  #531 (line in Coconut source)

_unsigned_str = _reader(_coconut_partial(_number_step, _re.compile(_syntax), _re.compile(_unfinished)))  #533 (line in Coconut source)
_unsigned_bytes = _reader(_coconut_partial(_number_step, _re.compile(_syntax.encode()), _re.compile(_unfinished.encode()))).__fmap__(  #534 (line in Coconut source)
    lambda parts: [part.decode() if (isinstance)(part, bytes) else part for part in parts])  #535 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def _number_parser(unsigned: Parser[T.Any], convert: _coconut.typing.Callable[[T.Any], T.Any]) -> Parser[Scientific]:  #539 (line in Coconut source)
    """scientific, given a parser of a number's parts, and how to make a str of an element of the input."""  #540 (line in Coconut source)
    _coconut_where_sign_0 = _element((_coconut_complex_partial(_coconut_in, {1: ("+", "-")}, 2, ())), "satisfy", convert).__alt__(Parser.__pure__(""))  #542 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_sign_0.__bind__)(lambda s: unsigned.__fmap__(lambda parts: _number(s, *parts)))  #541 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_parser)  #539 (line in Coconut source)


def _int_or_float(x: Scientific) -> _coconut.typing.Union[int, float]:  #545 (line in Coconut source)
    return int(x) if x.base10Exponent >= 0 else float(x)  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_or_float)  #545 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def _signed(minus: Parser[T.Any], plus: Parser[T.Any], p: Parser[T.Any]) -> Parser[T.Any]:  #549 (line in Coconut source)
    return _coconut_tail_call_of(minus.__bind__(lambda _: asParser(p).__fmap__((_coconut_minus))).__alt__(plus.__bind__(lambda _: p)).__alt__)(p)  #550 (line in Coconut source)


# Input that's an iterable of pieces:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signed)  #549 (line in Coconut source)


if TYPE_CHECKING:  #556 (line in Coconut source)
    Pieces = _coconut.TypeAliasType("Pieces", '_coconut.typing.Union[str, bytes, _coconut.typing.Iterable[(_coconut.typing.Union[str, bytes])]]')  # type: _coconut.typing.TypeAlias  #556 (line in Coconut source)
else:  #556 (line in Coconut source)
    Pieces = _coconut_type_alias('Pieces', '_coconut.typing.Union[str, bytes, _coconut.typing.Iterable[(_coconut.typing.Union[str, bytes])]]', _coconut.globals())  #556 (line in Coconut source)



@_coconut_tco  #559 (line in Coconut source)
def _parse_pieces(nil: _coconut.typing.Union[str, bytes], p: Parser[T.Any], s: Pieces) -> IResult:  #559 (line in Coconut source)
    """Runs p on as many pieces as it needs; in the result, the rest of the input is the same kind of thing as s."""  #560 (line in Coconut source)
    if (isinstance)(s, (str, bytes)):  #561 (line in Coconut source)
        return _coconut_tail_call_of(_fed)(parse(p, s), iter(()), nil)  #562 (line in Coconut source)
# (an empty piece would mean that the input has ended)
    pieces = (piece for piece in s if piece)  #564 (line in Coconut source)
    result = _fed(parse(p, next(pieces, nil)), pieces, nil)  #565 (line in Coconut source)
    return _coconut_tail_call_of(_with_rest)(lambda rest: _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (rest,), _coconut_eager_thunk(lambda: pieces)))) if rest else pieces, result)  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_pieces)  #559 (line in Coconut source)


@_coconut_tco  #569 (line in Coconut source)
def _fed(result: IResult, pieces: T.Iterator[T.Any], nil: _coconut.typing.Union[str, bytes]) -> IResult:  #569 (line in Coconut source)
    while True:  #569 (line in Coconut source)
        if (isinstance)(result, Partial):  #570 (line in Coconut source)
            try:  #571 (line in Coconut source)
                _coconut_tre_check_0 = _fed is _coconut_recursive_func_7  #571 (line in Coconut source)
            except _coconut.NameError:  #571 (line in Coconut source)
                _coconut_tre_check_0 = False  #571 (line in Coconut source)
            if _coconut_tre_check_0:  #571 (line in Coconut source)
                (result, pieces, nil,) = (result.resume(next(pieces, nil)), pieces, nil,)  #571 (line in Coconut source)
                continue  #571 (line in Coconut source)
            else:  #571 (line in Coconut source)
                return _coconut_tail_call_of(_fed)(result.resume(next(pieces, nil)), pieces, nil)  #571 (line in Coconut source)

        return result  #572 (line in Coconut source)
        return None  #569 (line in Coconut source)


_coconut_recursive_func_7 = _fed  #569 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fed)  #569 (line in Coconut source)


if TYPE_CHECKING:  #575 (line in Coconut source)
    def _with_rest(func: _coconut.typing.Callable[[T.Any], T.Any], result: IResult) -> IResult:  #575 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #575 (line in Coconut source)
else:  #575 (line in Coconut source)
    @_coconut_match_params('0 func, result', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "result": 'IResult', "return": 'IResult'})  #575 (line in Coconut source)
    def _with_rest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #575 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #575 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #575 (line in Coconut source)

        if TYPE_CHECKING:  #575 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #575 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #575 (line in Coconut source)
        if not _coconut_match_check_7:  #577 (line in Coconut source)
            if TYPE_CHECKING:  #577 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #577 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #577 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #577 (line in Coconut source)
                func = _coconut_sentinel  #577 (line in Coconut source)
                rest = _coconut_sentinel  #577 (line in Coconut source)
                x = _coconut_sentinel  #577 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #577 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #577 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1]  #577 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_71, Done):  #577 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is Done and _coconut.len(_coconut_match_temp_71) == 2 else _coconut_match_data_fields(_coconut_match_temp_71, Done, 'Done', 2)  #577 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #577 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_72[0]  #577 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_72[1]  #577 (line in Coconut source)
                        if not _coconut_match_kwargs:  #577 (line in Coconut source)
                            _coconut_match_check_7 = True  #577 (line in Coconut source)
            if _coconut_match_check_7:  #577 (line in Coconut source)
                func = _coconut_match_set_name_func  #577 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #577 (line in Coconut source)
                x = _coconut_match_set_name_x  #577 (line in Coconut source)

                return Done(func(rest), x)  #577 (line in Coconut source)

        if not _coconut_match_check_7:  #578 (line in Coconut source)
            if TYPE_CHECKING:  #578 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #578 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #578 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #578 (line in Coconut source)
                _coconut_match_set_name_contexts = _coconut_sentinel  #578 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #578 (line in Coconut source)
                func = _coconut_sentinel  #578 (line in Coconut source)
                rest = _coconut_sentinel  #578 (line in Coconut source)
                contexts = _coconut_sentinel  #578 (line in Coconut source)
                msg = _coconut_sentinel  #578 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #578 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #578 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1]  #578 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_73, Fail):  #578 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is Fail and _coconut.len(_coconut_match_temp_73) == 3 else _coconut_match_data_fields(_coconut_match_temp_73, Fail, 'Fail', 3)  #578 (line in Coconut source)
                    if _coconut_match_temp_74 is not None:  #578 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_74[0]  #578 (line in Coconut source)
                        _coconut_match_set_name_contexts = _coconut_match_temp_74[1]  #578 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_74[2]  #578 (line in Coconut source)
                        if not _coconut_match_kwargs:  #578 (line in Coconut source)
                            _coconut_match_check_7 = True  #578 (line in Coconut source)
            if _coconut_match_check_7:  #578 (line in Coconut source)
                func = _coconut_match_set_name_func  #578 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #578 (line in Coconut source)
                contexts = _coconut_match_set_name_contexts  #578 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #578 (line in Coconut source)

                return Fail(func(rest), contexts, msg)  #578 (line in Coconut source)

        if not _coconut_match_check_7:  #579 (line in Coconut source)
            if TYPE_CHECKING:  #579 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #579 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #579 (line in Coconut source)
                result = _coconut_sentinel  #579 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #579 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #579 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_75  #579 (line in Coconut source)
                if not _coconut_match_kwargs:  #579 (line in Coconut source)
                    _coconut_match_check_7 = True  #579 (line in Coconut source)
            if _coconut_match_check_7:  #579 (line in Coconut source)
                result = _coconut_match_set_name_result  #579 (line in Coconut source)

                return result  #579 (line in Coconut source)



        if _coconut_match_check_7 is False:  #575 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_rest:', _coconut_match_args, _coconut_match_kwargs)  #575 (line in Coconut source)




__all__ = [  #582 (line in Coconut source)
    "Parser",  #583 (line in Coconut source)
    "asParser",  #584 (line in Coconut source)
    "IResult",  #585 (line in Coconut source)
    "parse",  #586 (line in Coconut source)
    "parseOnly",  #587 (line in Coconut source)
    "feed",  #588 (line in Coconut source)
    "parseWith",  #589 (line in Coconut source)
    "parseTest",  #590 (line in Coconut source)
    "maybeResult",  #591 (line in Coconut source)
    "eitherResult",  #592 (line in Coconut source)
    "compareResults",  #593 (line in Coconut source)
    "satisfyElem",  #594 (line in Coconut source)
    "take",  #595 (line in Coconut source)
    "string",  #596 (line in Coconut source)
    "endOfInput",  #597 (line in Coconut source)
    "atEnd",  #598 (line in Coconut source)
    "match_",  #599 (line in Coconut source)
    "lookAhead",  #600 (line in Coconut source)
    "lazy", "_coconut_op_U3c_U3f_U3e"]  #601 (line in Coconut source)
