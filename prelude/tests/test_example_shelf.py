#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaf951a76

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_example_shelf.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for examples/shelf.coco."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from pathlib import Path  #4 (line in Coconut source)

from prelude.base.classes import liftIO  #6 (line in Coconut source)
from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.foldable import mapM_  #8 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Data.IORef import IORef  #11 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #11 (line in Coconut source)
from prelude.Data.IORef import newIORef  #11 (line in Coconut source)
from prelude.Data.IORef import readIORef  #11 (line in Coconut source)
from prelude.Database.Persist import Key  #12 (line in Coconut source)
from prelude.examples import shelf  #13 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Test")  # NOQA (used to visit the site)  #14 (line in Coconut source)
from prelude.Yesod.Test import *  # NOQA (used to visit the site)  #14 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (used to visit the site)  #14 (line in Coconut source)


@_coconut_tco  #17 (line in Coconut source)
def send_to(url: T.Any, **params: str) -> YesodExample[Unit]:  #17 (line in Coconut source)
    return _coconut_tail_call_of(request)(  #17 (line in Coconut source)
        setMethod(b"POST"),  #18 (line in Coconut source)
        setUrl(url),  #19 (line in Coconut source)
        addToken_("header"),  #20 (line in Coconut source)
        *starmap(addPostParam, params.items()))  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(send_to)  #17 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def post_form(url: str, **params: str) -> YesodExample[Unit]:  #25 (line in Coconut source)
    return _coconut_tail_call_of(request)(  #25 (line in Coconut source)
        setMethod(b"POST"),  #26 (line in Coconut source)
        setUrl(url),  #27 (line in Coconut source)
        addToken,  #28 (line in Coconut source)
        *starmap(addPostParam, params.items()))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(post_form)  #25 (line in Coconut source)


@do  #33 (line in Coconut source)
@_coconut_lazy_annotated  #34 (line in Coconut source)
async def joining(links: IORef[_coconut.typing.Sequence[str]], email: str) -> YesodExample[Unit]:  #34 (line in Coconut source)
    await get("/auth/page/email/register")  #35 (line in Coconut source)
    await post_form("/auth/page/email/register", email=email)  #36 (line in Coconut source)
    await get((await liftIO(readIORef(links)))[-1])  #37 (line in Coconut source)
    await request(  #38 (line in Coconut source)
        addRequestHeader(("Accept", b"text/html")),  #39 (line in Coconut source)
        setUrl("/auth/page/email/set-password"))  #40 (line in Coconut source)
    await post_form("/auth/page/email/set-password", new="hunter2", confirm="hunter2")  #42 (line in Coconut source)
    await followRedirect  #43 (line in Coconut source)
    return bodyContains(f"Hello, {email}!")  #44 (line in Coconut source)



@do  #47 (line in Coconut source)
@_coconut_lazy_annotated  #48 (line in Coconut source)
async def visit(links: IORef[_coconut.typing.Sequence[str]]) -> YesodExample[Unit]:  #48 (line in Coconut source)
    await get("/")  #49 (line in Coconut source)
    await bodyContains("Nobody has suggested anything yet.")  #50 (line in Coconut source)
    await htmlCount("form", 0)  #51 (line in Coconut source)
    await joining(links, "ada@example.com")  #52 (line in Coconut source)
    for_books = [("Emma", "Jane Austen"), ("Dracula", "Bram Stoker")]  #53 (line in Coconut source)
    if TYPE_CHECKING:  #54 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(do_(  #54 (line in Coconut source)
            get("/"),  #55 (line in Coconut source)
            request(  #56 (line in Coconut source)
                setMethod(b"POST"),  #57 (line in Coconut source)
                setUrl(shelf.ShelfR()),  #58 (line in Coconut source)
                addToken_("header"),  #59 (line in Coconut source)
                byLabelExact("Title", title),  #60 (line in Coconut source)
                byLabelExact("Author", author)),  #61 (line in Coconut source)
            followRedirect)) for  #63 (line in Coconut source)
            [title, author] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #54 (line in Coconut source)
    else:  #54 (line in Coconut source)
        @_coconut_tco  #54 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #54 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
            if TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_match_set_name_title = _coconut.unmatched  #54 (line in Coconut source)
                _coconut_match_set_name_author = _coconut.unmatched  #54 (line in Coconut source)
                title = _coconut.unmatched  #54 (line in Coconut source)
                author = _coconut.unmatched  #54 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #54 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((title, author))', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #54 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #54 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((title, author))', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
            _coconut_match_set_name_title = _coconut_match_temp_0[0]  #54 (line in Coconut source)
            _coconut_match_set_name_author = _coconut_match_temp_0[1]  #54 (line in Coconut source)
            if _coconut_match_kwargs:  #54 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((title, author))', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
            title = _coconut_match_set_name_title  #54 (line in Coconut source)
            author = _coconut_match_set_name_author  #54 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #54 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((title, author))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)
            return _coconut_tail_call_of(do_)(  #54 (line in Coconut source)
                get("/"),  #55 (line in Coconut source)
                request(  #56 (line in Coconut source)
                    setMethod(b"POST"),  #57 (line in Coconut source)
                    setUrl(shelf.ShelfR()),  #58 (line in Coconut source)
                    addToken_("header"),  #59 (line in Coconut source)
                    byLabelExact("Title", title),  #60 (line in Coconut source)
                    byLabelExact("Author", author)),  #61 (line in Coconut source)
                followRedirect)  #63 (line in Coconut source)

    await mapM_((((lambda _coconut_lambda_arg_0: ([(do_(  #54 (line in Coconut source)
        get("/"),  #55 (line in Coconut source)
        request(  #56 (line in Coconut source)
            setMethod(b"POST"),  #57 (line in Coconut source)
            setUrl(shelf.ShelfR()),  #58 (line in Coconut source)
            addToken_("header"),  #59 (line in Coconut source)
            byLabelExact("Title", title),  #60 (line in Coconut source)
            byLabelExact("Author", author)),  #61 (line in Coconut source)
        followRedirect)) for  #63 (line in Coconut source)
        [title, author] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #54 (line in Coconut source)
        , for_books)  #64 (line in Coconut source)
    await htmlCount("button.chosen", 2)  #65 (line in Coconut source)
    # (taking a vote back)
    await send_to(shelf.VoteR(Key(shelf.Book, 2)))  #67 (line in Coconut source)
    await followRedirect  #68 (line in Coconut source)
    await htmlCount("button.chosen", 1)  #69 (line in Coconut source)
    await bodyContains("Emma</i> by Jane Austen: 1")  #70 (line in Coconut source)
    await bodyContains("Dracula</i> by Bram Stoker: 0")  #71 (line in Coconut source)
    await send_to(shelf.VoteR(Key(shelf.Book, 9)))  #72 (line in Coconut source)
    await statusIs(404)  #73 (line in Coconut source)
    await get("/")  #74 (line in Coconut source)
    await send_to("/auth/logout")  #75 (line in Coconut source)
    await followRedirect  #76 (line in Coconut source)
    return htmlCount("button", 0)  #77 (line in Coconut source)



def test_shelf(tmp_path: Path) -> None:  #80 (line in Coconut source)
    links = unIO(newIORef([]))  #81 (line in Coconut source)
    send = lambda _, url: modifyIORef(links, lambda xs: [*xs, url])  #82 (line in Coconut source)
    unIO(shelf.with_shelf(  #83 (line in Coconut source)
        str(tmp_path / "shelf.db"),  #84 (line in Coconut source)
        send,  #85 (line in Coconut source)
        lambda site: runYesodExample(testApp(site), visit(links))))  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shelf)  #80 (line in Coconut source)
