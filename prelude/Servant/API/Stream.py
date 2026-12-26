#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x99989fbe

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Servant/API/Stream.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.API.Stream: results and bodies that are sent a piece at a time.

    numbers = "numbers" / StreamGet(NewlineFraming, JSON, int)

    def handler() -> Handler[Source[int]] = return_(yieldMany(range(10**6)))

A stream is a conduit (Haskell's servant has a SourceIO of its own; this is what
servant-conduit makes it), and the framing says how to tell one piece from the
next. In a client, the conduit reads the response as it's run, so run it with
runConduitRes, which closes the connection.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.do_notation import do  #16 (line in Coconut source)

from prelude.base.classes import Monadic  #18 (line in Coconut source)
from prelude.base.classes import bind  #18 (line in Coconut source)
from prelude.base.types import Either  #19 (line in Coconut source)
from prelude.base.types import either  #19 (line in Coconut source)
from prelude.Control.Applicative import alt  #20 (line in Coconut source)
from prelude.Control.Monad import void  #21 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import Parser  #22 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import endOfInput  #22 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import takeWhile  #22 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import word8  #22 (line in Coconut source)
import prelude.Data.Attoparsec.ByteString as _A  #23 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import decimal  #24 (line in Coconut source)
import prelude.Data.Attoparsec.ByteString.Char8 as _Char8  #25 (line in Coconut source)
from prelude.Data.Conduit import Conduit  #26 (line in Coconut source)
from prelude.Data.Conduit import fuse  #26 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import conduitParser  #27 (line in Coconut source)
from prelude.Data.Conduit.Combinators import map  #28 (line in Coconut source)
from prelude.Data.Conduit.Combinators import yieldMany  #28 (line in Coconut source)
from prelude.Servant.API.Internal import Stream  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Servant.API.Internal import StreamBody  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Servant.API.Internal import StreamGet  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Servant.API.Internal import StreamPost  # NOQA (re-exported)  #29 (line in Coconut source)


class Framing():  #32 (line in Coconut source)
    """
    class FramingRender strategy where
        framingRender :: Monad m => Proxy strategy -> (a -> ByteString) -> SourceT m a -> SourceT m ByteString
    class FramingUnrender strategy where
        framingUnrender :: Monad m => Proxy strategy -> (ByteString -> Either String a) -> SourceT m ByteString -> SourceT m a
    -- a way to tell one piece from the next, which is a class (as a content
    --  type is), whose static methods make conduits
    """  #40 (line in Coconut source)

    @staticmethod  #42 (line in Coconut source)
    def framingRender(render: _coconut.typing.Callable[[T.Any], bytes]) -> Conduit[T.Any, bytes]:  #43 (line in Coconut source)
        ...  #43 (line in Coconut source)


    @staticmethod  #45 (line in Coconut source)
    def framingUnrender(parse: _coconut.typing.Callable[[bytes], Either[str, T.Any]]) -> Conduit[bytes, T.Any]:  #46 (line in Coconut source)
        ...  #46 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #46 (line in Coconut source)

class NoFraming(Framing):  #49 (line in Coconut source)
    """
    data NoFraming
    -- each piece that arrives is one, so it's only good for bytes and text
    --  (whose pieces needn't be the ones that were sent)
    """  #54 (line in Coconut source)

    @staticmethod  #56 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def framingRender(render: _coconut.typing.Callable[[T.Any], bytes]) -> Conduit[T.Any, bytes]:  #57 (line in Coconut source)
        return _coconut_tail_call_of(map)(render)  #57 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def framingUnrender(  #60 (line in Coconut source)
        parse: _coconut.typing.Callable[[bytes], Either[str, T.Any]]  #61 (line in Coconut source)
        ) -> Conduit[bytes, T.Any]:  #62 (line in Coconut source)
        return _coconut_tail_call_of(map)(_coconut_partial(_or_fail, parse))  #62 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #60 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #60 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def _or_fail(  #65 (line in Coconut source)
    parse: _coconut.typing.Callable[[bytes], Either[str, T.Any]],  #66 (line in Coconut source)
    piece: bytes  #67 (line in Coconut source)
    ) -> T.Any:  #68 (line in Coconut source)
    return _coconut_tail_call_of(either)(_fail, ident, parse(piece))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_fail)  #65 (line in Coconut source)


def _fail(message: str) -> T.Any:  #71 (line in Coconut source)
    raise ValueError(message)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #71 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _pieces(  #75 (line in Coconut source)
    piece: Parser[bytes],  #76 (line in Coconut source)
    parse: _coconut.typing.Callable[[bytes], Either[str, T.Any]]  #77 (line in Coconut source)
    ) -> Conduit[bytes, T.Any]:  #78 (line in Coconut source)
    if TYPE_CHECKING:  #79 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_or_fail(parse, x)) for [_coconut_wildcard, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #79 (line in Coconut source)
    else:  #79 (line in Coconut source)
        @_coconut_tco  #79 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #79 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #79 (line in Coconut source)
                x = _coconut_sentinel  #79 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #79 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, x))', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #79 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #79 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, x))', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[1]  #79 (line in Coconut source)
            if _coconut_match_kwargs:  #79 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, x))', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)
            x = _coconut_match_set_name_x  #79 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #79 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #79 (line in Coconut source)
            return _coconut_tail_call_of(_or_fail)(parse, x)  #79 (line in Coconut source)

    return _coconut_tail_call_of(fuse)(conduitParser(piece), map(((lambda _coconut_lambda_arg_0: ([(_or_fail(parse, x)) for [_coconut_wildcard, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #75 (line in Coconut source)


class NewlineFraming(Framing):  #82 (line in Coconut source)
    """
    data NewlineFraming
    -- each piece is a line, as JSON always can be
    """  #86 (line in Coconut source)

    @staticmethod  #88 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def framingRender(render: _coconut.typing.Callable[[T.Any], bytes]) -> Conduit[T.Any, bytes]:  #89 (line in Coconut source)
        return _coconut_tail_call_of(map)(  #89 (line in Coconut source)
            lambda x: render(x) + b"\n")  #90 (line in Coconut source)


    @staticmethod  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def framingUnrender(  #94 (line in Coconut source)
        parse: _coconut.typing.Callable[[bytes], Either[str, T.Any]]  #95 (line in Coconut source)
        ) -> Conduit[bytes, T.Any]:  #96 (line in Coconut source)
        return _coconut_tail_call_of(_pieces)(_line, parse)  #96 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #94 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #94 (line in Coconut source)

_line: Parser[bytes] = (bind)(takeWhile(lambda c: c != 10),  #99 (line in Coconut source)
    (lambda line: (bind)((alt)(void(word8(10)), endOfInput), (lambda _: Parser.__pure__(line)))))  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)


class NetstringFraming(Framing):  #104 (line in Coconut source)
    """
    data NetstringFraming
    -- each piece is a netstring, such as 5:hello,
    """  #108 (line in Coconut source)

    @staticmethod  #110 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def framingRender(render: _coconut.typing.Callable[[T.Any], bytes]) -> Conduit[T.Any, bytes]:  #111 (line in Coconut source)
        return _coconut_tail_call_of(map)(lambda x: (lambda piece: b"%d:%s," % (len(piece), piece))(render(x)))  #112 (line in Coconut source)


    @staticmethod  #114 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def framingUnrender(  #115 (line in Coconut source)
        parse: _coconut.typing.Callable[[bytes], Either[str, T.Any]]  #116 (line in Coconut source)
        ) -> Conduit[bytes, T.Any]:  #117 (line in Coconut source)
        return _coconut_tail_call_of(_pieces)(_netstring(), parse)  #117 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #115 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #115 (line in Coconut source)

@do  #120 (line in Coconut source)
async def _netstring() -> Parser[bytes]:  #121 (line in Coconut source)
    n = await decimal  #122 (line in Coconut source)
    await _Char8.char(":")  #123 (line in Coconut source)
    piece = await _A.take(n)  #124 (line in Coconut source)
    await _Char8.char(",")  #125 (line in Coconut source)
    return Parser.__pure__(piece)  #126 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_netstring)  #120 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def toSourceIO(xs: T.Any) -> T.Any:  #129 (line in Coconut source)
    """
    toSourceIO :: ToSourceIO chunk a => a -> SourceIO chunk
    -- a conduit is one already, and any iterable can be made into one
    """  #133 (line in Coconut source)
    if (isinstance)(xs, Monadic):  #134 (line in Coconut source)
        return xs  #134 (line in Coconut source)
    return _coconut_tail_call_of(yieldMany)(xs)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSourceIO)  #129 (line in Coconut source)


__all__ = [  #137 (line in Coconut source)
    "Framing",  #138 (line in Coconut source)
    "NoFraming",  #139 (line in Coconut source)
    "NewlineFraming",  #140 (line in Coconut source)
    "NetstringFraming",  #141 (line in Coconut source)
    "toSourceIO"]  #142 (line in Coconut source)
